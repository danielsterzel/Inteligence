from app.repositories.ChunkRepository import ChunkRepository
from app.services.Embeddings import EmbeddingService


class SemanticSearch:

    def __init__(self, db):
        self.embedding_service = EmbeddingService()
        self.chunk_repository = ChunkRepository(db)

    async def search(self, text: str):
        embed = self.embedding_service.embed_query(text)

        chunks = await self.chunk_repository.get_similar_by_limit_asc(
            embed.text_embedding,
            limit=5
        )

        return chunks, embed.tokens