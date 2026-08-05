from sqlalchemy.orm import selectinload

from app.repositories.RepositoryBase import RepositoryBase

from app.model.Chunk import Chunk

from sqlalchemy import select

class ChunkRepository(RepositoryBase[Chunk]):

    async def get_similar_by_limit_asc(self, query_embedding: list[float], limit: int = 5) -> list[tuple[Chunk, float]]:

        distance = Chunk.embedding.cosine_distance(query_embedding).label("distance")

        query = (
            select(Chunk, distance)
            .options(selectinload(Chunk.note))
            .order_by(distance)
            .limit(limit)
        )

        result = await self.db.execute(query)

        return [(row.Chunk, float(row.distance)) for row in result.all()]