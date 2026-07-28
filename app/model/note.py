
from app.db.base import Base

from typing import TYPE_CHECKING

from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, UniqueConstraint, Index, DateTime
from sqlalchemy.dialects.postgresql import JSONB, ARRAY

from datetime import datetime

import uuid

if TYPE_CHECKING:
    from app.model.chunk import Chunk
    from app.model.note_link import NoteLink


class Note(Base):
    __tablename__ = "notes"
    __table_args__ = (
        UniqueConstraint(
            "relative_path",
            name="uq_notes_relative_path",
        ),
        Index("ix_notes_content_hash", "content_hash"),
    )

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )

    relative_path: Mapped[str] = mapped_column(String(1024))

    title: Mapped[str] = mapped_column(String(512))
    content_hash: Mapped[str] = mapped_column(String(64))
    frontmatter: Mapped[dict] = mapped_column(JSONB, default=dict)

    tags: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)

    wikilinks: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)

    file_modified_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )

    chunks: Mapped[list["Chunk"]] = relationship(
        back_populates="note", cascade="all, delete-orphan", passive_deletes=True
    )

    outgoing_links: Mapped[list["NoteLink"]] = relationship(
        foreign_keys="NoteLink.source_note_id",
        back_populates="source_note",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    incoming_links: Mapped[list["NoteLink"]] = relationship(
        foreign_keys="NoteLink.target_note_id",
        back_populates="target_note",
        passive_deletes=True,
    )
