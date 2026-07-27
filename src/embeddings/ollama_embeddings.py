import numpy as np
import ollama

from config.logger import logger
from src.embeddings.embedding_interface import EmbeddingProvider


class OllamaEmbeddingProvider(EmbeddingProvider):
    """
    Embedding provider backed by Ollama.
    """

    def __init__(self, model_name: str = "nomic-embed-text"):
        self.model_name = model_name

    def embed_text(self, text: str) -> np.ndarray:
        """
        Generate embedding for a single text.
        """

        logger.debug("Generating embedding...")

        response = ollama.embed(
            model=self.model_name,
            input=text,
        )

        vector = np.asarray(
            response["embeddings"][0],
            dtype=np.float32,
        )

        logger.debug(
            f"Generated embedding with dimension {vector.shape[0]}"
        )

        return vector

    def embed_batch(
        self,
        texts: list[str],
    ) -> list[np.ndarray]:
        """
        Generate embeddings for multiple texts.
        """

        logger.info(
            f"Generating embeddings for {len(texts)} chunks."
        )

        response = ollama.embed(
            model=self.model_name,
            input=texts,
        )

        return [
            np.asarray(
                embedding,
                dtype=np.float32,
            )
            for embedding in response["embeddings"]
        ]