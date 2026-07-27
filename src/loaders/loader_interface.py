from abc import ABC, abstractmethod
from pathlib import Path

from .document import Document


class BaseLoader(ABC):

    @abstractmethod
    def load(self, file_path: Path) -> Document:
        """
        Load a document and return a Document object.
        """
        raise NotImplementedError