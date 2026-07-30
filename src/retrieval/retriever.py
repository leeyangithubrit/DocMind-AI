from config.constants import DEFAULT_TOP_K
from config.logger import logger

from src.domain.chunk import DocumentChunk
from src.embeddings.embedding_interface import EmbeddingProvider
from src.retrieval.retrieval_interface import RetrievalService
from src.vectorstore.vectorstore_interface import VectorStore


class SemanticRetriever(RetrievalService):
    """
    Semantic retriever that converts a query into an embedding
    and retrieves the most relevant chunks from the vector store.
    """

    def __init__(
        self,
        embedding_provider: EmbeddingProvider,
        vector_store: VectorStore,
    ):
        self.embedding_provider = embedding_provider
        self.vector_store = vector_store

    def retrieve(
        self,
        query: str,
        top_k: int = DEFAULT_TOP_K,
    ) -> list[DocumentChunk]:

        logger.info(f"Retrieving documents for query: {query}")

        query_embedding = self.embedding_provider.embed_text(query)

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
        )

        logger.info(
            f"Retrieved {len(results)} relevant chunks."
        )

        return results