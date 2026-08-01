from __future__ import annotations

from typing import TYPE_CHECKING
import frontmatter
from dataclasses import dataclass
import re

if TYPE_CHECKING:
    from app.indexing.Scanner import ScannerOutput


class NoteParser:
    WIKILINK_PATTERN = re.compile(r"\[\[([^\[\]]+)]]")

    @staticmethod
    def _parse_tags(tags: object) -> list[str]:

        if isinstance(tags, list):
            tags = [str(tag) for tag in tags]
        elif isinstance(tags, str):
            tags = [tags]
        else:
            tags = []

        return tags

    def _extract_wikilinks(self, content: str) -> list[str]:

        wikilinks = []

        for raw_link in self.WIKILINK_PATTERN.findall(content):
            wikilink = raw_link.split("|", maxsplit=1)[0].strip()

            wikilink_name = wikilink.split("#", maxsplit=1)[0].strip()

            if not wikilink_name:
                continue

            wikilinks.append(wikilink_name)
        return list(dict.fromkeys(wikilinks))

    def parse(self, scanned_file: "ScannerOutput") -> ParsedNote:

        document = frontmatter.loads(scanned_file.content)

        metadata = dict(document.metadata)
        body = document.content

        tags = metadata.get("tags", [])

        tags = self._parse_tags(tags)

        wikilinks = self._extract_wikilinks(body)
        title = metadata.get("title") or scanned_file.relative_path.stem

        return ParsedNote(
            title=title,
            frontmatter=metadata,
            content=body,
            tags=tags,
            wikilinks=wikilinks,
        )


@dataclass
class ParsedNote:
    title: str
    frontmatter: dict
    content: str
    tags: list[str]
    wikilinks: list[str]
