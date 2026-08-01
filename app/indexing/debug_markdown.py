from app.indexing.Chunker import Chunker
from app.indexing.Parser import ParsedNote

parsed_note = ParsedNote(
    title="title",
    frontmatter={"something": "something"},
    content="""# Python

Opis Pythona.

## FastAPI

Opis FastAPI.

## SQLAlchemy

Opis SQLAlchemy.
""",
    tags=["#fuck", "#me"],
    wikilinks=[],
)
chunker = Chunker()

chunks = chunker.chunk(parsed_note)

for chunk in chunks:
    print(chunk.page_content)
    print(chunk.metadata)
    print("---")
