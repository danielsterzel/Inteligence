from sqlalchemy import select

from app.repositories.RepositoryBase import RepositoryBase
from app.model.Note import Note


class NoteRepository(RepositoryBase[Note]):
    ...

    async def get_by_title(self, title: str) -> Note | None:

        query = select(Note).where(Note.title == title)

        result = await self.db.execute(query)

        return result.scalar_one_or_none()
