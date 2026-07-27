from abc import ABC, abstractmethod
import numpy as np


class EmbeddingProvider(ABC):

    @abstractmethod
    def embed_text(self, text: str) -> np.ndarray:
        pass

    @abstractmethod
    def embed_batch(
        self,
        texts: list[str],
    ) -> list[np.ndarray]:
        pass