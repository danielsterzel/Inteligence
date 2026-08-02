from __future__ import annotations

from typing import TYPE_CHECKING

from typing import Generator
from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

if TYPE_CHECKING:
    from app.indexing.Parser import ParsedNote


class Chunker:
    def __init__(self):
        self.splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=[
                ("#", "h1"),
                ("##", "h2"),
                ("###", "h3"),
                ("####", "h4"),
            ],
            strip_headers=False,
        )

    # Split large markdown sections into smaller chunks to stay within
    # the embedding model's maximum token limit.
    def chunk(self, parsed: "ParsedNote") -> Generator[Document]:
        chunks = self.splitter.split_text(parsed.content)

        for chunk in chunks:
            chunk.metadata.update(
                {
                    **parsed.frontmatter,
                    "title": parsed.title,
                    "tags": parsed.tags,
                    "wikilinks": parsed.wikilinks,
                }
            )

            yield chunk
