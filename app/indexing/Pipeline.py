from sqlalchemy.ext.asyncio import AsyncSession

from app.model.Note import Note
from app.model.Chunk import Chunk
from app.model.NoteLink import NoteLink

from app.services.Embeddings import EmbeddingService

from app.repositories import NoteRepository, NoteLinkRepository, ChunkRepository

from app.indexing.Parser import NoteParser
from app.indexing.Chunker import Chunker
from app.indexing.Scanner import Scanner
from pathlib import Path
from app.core.Config import settings


class Pipeline:
    def __init__(
        self,
        extensions: set[str],
        limit: int | None,
        db: AsyncSession,
        root_dir=Path(settings.doc_root_dir),
    ):
        self.extensions = extensions
        self.scanner = Scanner(extensions=extensions)
        self.parser = NoteParser()
        self.chunker = Chunker()
        self.root_dir = Path(root_dir)
        self.limit = limit

        self.note_repository = NoteRepository.NoteRepository(db=db)
        self.chunk_repository = ChunkRepository.ChunkRepository(db=db)
        self.note_link_repository = NoteLinkRepository.NoteLinkRepository(db=db)

        self.embedding_service = EmbeddingService()

        self.db = db

    async def find_note_links(self, note: Note) -> None:

        for wikilink in note.wikilinks:
            target = await self.note_repository.get_by_title(wikilink)

            note_link = NoteLink(
                source_note=note, target_note=target, target_name=wikilink
            )

            await self.note_link_repository.save(note_link)

    async def invoke(self) -> None:

        limit = self.limit if self.limit else 100

        indexed_notes: list[Note] = []

        for scan_result in self.scanner.scan_files(self.root_dir, limit=limit):
            parsed_file = self.parser.parse(scan_result)

            note = Note(
                relative_path=str(scan_result.relative_path),
                title=parsed_file.title,
                content_hash=scan_result.content_hash,
                frontmatter=parsed_file.frontmatter,
                tags=parsed_file.tags,
                wikilinks=parsed_file.wikilinks,
                file_modified_at=scan_result.file_modified_at,
            )
            await self.note_repository.save(note)

            indexed_notes.append(note)

            for position, document in enumerate(self.chunker.chunk(parsed=parsed_file)):
                heading_path = [
                    document.metadata[key]
                    for key in ("h1", "h2", "h3", "h4")
                    if key in document.metadata
                ]

                heading = heading_path[-1] if heading_path else None
                heading_level = len(heading_path) if heading_path else None

                embedd_output = self.embedding_service.embed(document.page_content)

                chunk = Chunk(
                    note=note,
                    position=position,
                    heading=heading,
                    heading_path=heading_path,
                    heading_level=heading_level,
                    content=document.page_content,
                    token_count=embedd_output.tokens,
                    embedding=embedd_output.text_embedding,
                )

                await self.chunk_repository.save(chunk)

        for note in indexed_notes:
            await self.find_note_links(note=note)

        await self.db.commit()
