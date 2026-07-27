from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

import numpy as np


@dataclass(slots=True)
class DocumentChunk:
    """
    Represents a chunk of a source document.
    """

    chunk_id: int

    chunk_uuid: str = field(
        default_factory=lambda: str(uuid4())
    )

    text: str = ""

    source_document: str = ""

    metadata: dict[str, Any] = field(default_factory=dict)

    embedding: np.ndarray | None = None