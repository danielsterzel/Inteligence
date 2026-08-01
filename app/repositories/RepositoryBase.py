from sqlalchemy.ext.asyncio import AsyncSession


class RepositoryBase[T]:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def save(self, obj: T) -> None:

        self.db.add(obj)
        await self.db.flush([obj])
        await self.db.refresh(obj)
