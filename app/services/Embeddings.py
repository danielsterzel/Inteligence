from sentence_transformers import SentenceTransformer
from dataclasses import dataclass


@dataclass
class EmbeddingOutput:
    text_embedding: list[float]
    tokens: int


class EmbeddingService:
    model_name = "intfloat/multilingual-e5-small"

    def __init__(self):
        self.model = SentenceTransformer(self.model_name)

    def token_count(self, text: str) -> int:

        return len(self.model.tokenizer.encode(text, add_special_tokens=False))

    def embed(self, text: str) -> EmbeddingOutput:

        embedding = self.model.encode(f"passage: {text}", normalize_embeddings=True)

        return EmbeddingOutput(
            text_embedding=embedding.tolist(), tokens=self.token_count(text)
        )

    def embed_query(self, text: str) -> EmbeddingOutput:
        embedding = self.model.encode(
            f"query: {text}",
            normalize_embeddings=True,
        )

        return EmbeddingOutput(
            text_embedding=embedding.tolist(),
            tokens=self.token_count(text),
        )
