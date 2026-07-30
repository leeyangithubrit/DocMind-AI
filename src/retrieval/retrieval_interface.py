from abc import ABC, abstractmethod

from src.domain.chunk import DocumentChunk


class RetrievalService(ABC):
    """
    Abstract interface for retrieval services.
    """

    @abstractmethod
    def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[DocumentChunk]:
        """
        Retrieve the most relevant document chunks
        for a given user query.
        """
        raise NotImplementedError