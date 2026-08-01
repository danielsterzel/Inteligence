import uuid

from typing import TYPE_CHECKING

from app.db.Base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from pgvector.sqlalchemy import Vector
from sqlalchemy import String, UniqueConstraint, ForeignKey, Integer, Text
from sqlalchemy.dialects.postgresql import ARRAY

if TYPE_CHECKING:
    from app.model.Note import Note


class Chunk(Base):
    __tablename__ = "chunk"

    __table_args__ = (
        UniqueConstraint("note_id", "position", name="uq_chunks_note_position"),
    )

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )

    note_id: Mapped[str] = mapped_column(
        ForeignKey("notes.id", ondelete="CASCADE"),
    )
    position: Mapped[int] = mapped_column(Integer)

    heading: Mapped[str | None] = mapped_column(String(512))
    heading_level: Mapped[int | None] = mapped_column(Integer)
    heading_path: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)

    content: Mapped[str] = mapped_column(Text)

    token_count: Mapped[int] = mapped_column(Integer)
    embedding: Mapped[list[float]] = mapped_column(Vector(384))

    note: Mapped["Note"] = relationship(back_populates="chunks")
