from abc import ABC, abstractmethod

from src.domain.chunk import DocumentChunk


class VectorStore(ABC):
    """
    Abstract interface for vector stores.
    """

    @abstractmethod
    def add_documents(
        self,
        chunks: list[DocumentChunk],
    ) -> None:
        """
        Add embedded document chunks to the vector store.
        """
        raise NotImplementedError

    @abstractmethod
    def search(
        self,
        query_embedding,
        top_k: int = 5,
    ) -> list[DocumentChunk]:
        """
        Return the most similar document chunks.
        """
        raise NotImplementedError

    @abstractmethod
    def save(self) -> None:
        """
        Persist the vector store.
        """
        raise NotImplementedError

    @abstractmethod
    def load(self) -> None:
        """
        Load a previously saved vector store.
        """
        raise NotImplementedError