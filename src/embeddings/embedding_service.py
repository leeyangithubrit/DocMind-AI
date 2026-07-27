from config.logger import logger
from src.embeddings.embedding_interface import EmbeddingProvider
from src.domain.chunk import DocumentChunk


class EmbeddingService:
    """
    Applies embeddings to DocumentChunk objects.
    """

    def __init__(self, provider: EmbeddingProvider):
        self.provider = provider

    def embed_chunks(
        self,
        chunks: list[DocumentChunk],
    ) -> list[DocumentChunk]:

        logger.info(f"Embedding {len(chunks)} chunks.")

        texts = [chunk.text for chunk in chunks]

        vectors = self.provider.embed_batch(texts)

        for chunk, vector in zip(chunks, vectors):
            chunk.embedding = vector

        logger.info("Embeddings generated successfully.")

        return chunks