import json

from app.services.OllamaService import OllamaService
from app.services.SemanticSearch import SemanticSearch


class RAGService:

    def __init__(self, db):
        self.semantic_search = SemanticSearch(db)
        self.ollama_service = OllamaService()

    async def query(self, question: str) -> str:

        chunks, _ = await self.semantic_search.search(question)

        context_items = [
            {
                "source": chunk.note.title,
                "heading": chunk.heading,
                "content": chunk.content
            }
            for chunk, distance in chunks
        ]

        context = json.dumps(
            context_items,
            ensure_ascii=False,
            indent=2
        )


        return await self.ollama_service.generate(question, context)