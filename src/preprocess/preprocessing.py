import re

from config.logger import logger
from src.loaders.document import Document


class TextPreprocessor:
    """
    Cleans extracted PDF text before chunking.

    Responsibilities:
    - Normalize line endings
    - Remove invisible Unicode characters
    - Normalize whitespace
    - Remove excessive blank lines
    """

    def preprocess(self, document: Document) -> Document:
        """
        Clean the document text.

        Args:
            document: Parsed document.

        Returns:
            Cleaned Document object.
        """

        logger.info(f"Preprocessing document: {document.filename}")

        text = document.text

        text = self._normalize_newlines(text)
        text = self._remove_invisible_characters(text)
        text = self._normalize_whitespace(text)
        text = self._remove_extra_blank_lines(text)

        document.text = text

        logger.info(f"Preprocessing completed: {document.filename}")

        return document

    def _normalize_newlines(self, text: str) -> str:
        """
        Convert all newline formats to Unix style.
        """
        return text.replace("\r\n", "\n").replace("\r", "\n")

    def _remove_invisible_characters(self, text: str) -> str:
        """
        Remove zero-width and invisible Unicode characters.
        """
        return re.sub(r"[\u200b-\u200d\uFEFF]", "", text)

    def _normalize_whitespace(self, text: str) -> str:
        """
        Remove extra spaces while preserving line structure.
        """
        cleaned_lines = []

        for line in text.split("\n"):
            cleaned_lines.append(" ".join(line.split()))

        return "\n".join(cleaned_lines)

    def _remove_extra_blank_lines(self, text: str) -> str:
        """
        Replace multiple blank lines with a maximum of one blank line.
        """
        return re.sub(r"\n{3,}", "\n\n", text).strip()