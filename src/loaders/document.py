from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class Document:
    filename: str
    file_path: Path
    text: str
    page_count: int
    metadata: dict[str, Any] = field(default_factory=dict)