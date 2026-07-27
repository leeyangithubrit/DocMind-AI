from pathlib import Path

import faiss
import numpy as np

from config.logger import logger
from src.domain.chunk import DocumentChunk
from src.vectorstore.vectorstore_interface import VectorStore


class FAISSStore(VectorStore):
    """
    FAISS implementation of the VectorStore interface.
    """

    def __init__(
        self,
        dimension: int = 768,
        index_path: str = "data/vectorstore/faiss.index",
    ):
        self.dimension = dimension
        self.index_path = Path(index_path)

        # L2 (Euclidean Distance) index
        self.index = faiss.IndexFlatL2(dimension)

        # Mapping: FAISS row id -> DocumentChunk
        self.document_map: dict[int, DocumentChunk] = {}

        logger.info("FAISS vector store initialized.")

    def add_documents(
        self,
        chunks: list[DocumentChunk],
    ) -> None:
        """
        Add embedded document chunks to the FAISS index.
        """

        if not chunks:
            logger.warning("No chunks to add.")
            return

        # Ensure all chunks have embeddings
        for chunk in chunks:
            if chunk.embedding is None:
                raise ValueError(
                    f"Chunk {chunk.chunk_uuid} has no embedding."
                )

        vectors = np.vstack(
            [chunk.embedding for chunk in chunks]
        ).astype(np.float32)

        # Store current index size before adding vectors
        start_index = self.index.ntotal

        # Add vectors to FAISS
        self.index.add(vectors)

        # Maintain mapping between FAISS row and DocumentChunk
        for offset, chunk in enumerate(chunks):
            self.document_map[start_index + offset] = chunk

        logger.info(
            f"Added {len(chunks)} chunks to FAISS."
        )

    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5,
    ) -> list[DocumentChunk]:
        """
        Search for the most similar document chunks.
        """

        if self.index.ntotal == 0:
            logger.warning("FAISS index is empty.")
            return []

        query = np.asarray(
            [query_embedding],
            dtype=np.float32,
        )

        distances, indices = self.index.search(
            query,
            top_k,
        )

        results: list[DocumentChunk] = []

        for idx in indices[0]:
            if idx == -1:
                continue

            chunk = self.document_map.get(idx)

            if chunk is not None:
                results.append(chunk)

        logger.info(
            f"Retrieved {len(results)} matching chunks."
        )

        return results

    def save(self) -> None:
        """
        Save the FAISS index to disk.
        """

        self.index_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        faiss.write_index(
            self.index,
            str(self.index_path),
        )

        logger.info(
            f"Saved FAISS index to {self.index_path}"
        )

    def load(self) -> None:
        """
        Load the FAISS index from disk.
        """

        if not self.index_path.exists():
            raise FileNotFoundError(
                f"FAISS index not found: {self.index_path}"
            )

        self.index = faiss.read_index(
            str(self.index_path)
        )

        logger.info(
            f"Loaded FAISS index from {self.index_path}"
        )