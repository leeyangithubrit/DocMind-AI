from dataclasses import dataclass

import numpy as np


@dataclass(slots=True)
class EmbeddingResult:
    """
    Represents a generated embedding.
    """

    model_name: str

    dimensions: int

    vector: np.ndarray