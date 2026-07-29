
from __future__ import annotations
from pathlib import Path
from dataclasses import dataclass
from datetime import datetime, UTC
from typing import Iterator
from itertools import islice
import hashlib

class Scanner:
    def __init__(self, extensions: set[str]):

        self.extensions = extensions or {".md", ".txt", ".pdf", ".log"}


    def _yield_files(self, relative_path: Path) -> Iterator[Path]:

        for path in relative_path.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix.lower() not in self.extensions:
                continue
            yield path

    def _process_file(self, filepath: Path, root: Path):

        if filepath.suffix == ".pdf":
            content = self._read_pdf(filepath)
        else:
            content = filepath.read_text(encoding="utf-8")

        content_buffer = filepath.read_bytes()
        content_hash = hashlib.sha256(content_buffer).hexdigest()

        abspath = filepath.resolve()
        relative_path = abspath.relative_to(root)
        file_modified_at = datetime.fromtimestamp(
            abspath.stat().st_mtime,
            tz=UTC
        )

        return ScannerOutput(abspath, relative_path, content, content_hash, file_modified_at)

    def _read_pdf(self, filepath: Path) -> str:
        raise NotImplementedError(
            f"PDF loader is not implemented for: {filepath}"
        )

    def scan_files(self, relative_path: Path, limit=100):
        for path in islice(self._yield_files(relative_path=relative_path), limit):

            yield self._process_file(path, relative_path)



@dataclass
class ScannerOutput:
    absolute_path: Path
    relative_path: Path
    content: str
    content_hash: str
    file_modified_at: datetime