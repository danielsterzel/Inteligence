from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.model.note import Note


class NoteLink(Base):
    __tablename__ = "note_links"

    __table_args__ = (Index(
        "ix_note_links_target_note_id",
        "target_note_id"
    ),)

    source_note_id: Mapped[str] = mapped_column(
        ForeignKey("notes.id", ondelete="CASCADE"),
        primary_key=True,
    )

    target_note_id: Mapped[str | None] = mapped_column(
        ForeignKey("notes.id", ondelete="SET NULL"),
    )

    target_name: Mapped[str] = mapped_column(
        String(512),
        primary_key=True,
    )

    source_note: Mapped["Note"] = relationship(
        foreign_keys=[source_note_id],
        back_populates="outgoing_links",
    )

    target_note: Mapped["Note | None"] = relationship(
        foreign_keys=[target_note_id],
        back_populates="incoming_links",
    )