from pathlib import Path

import fitz  # PyMuPDF

from config.logger import logger
from src.core.exceptions import PDFProcessingError

from .document import Document
from .loader_interface import BaseLoader


class PDFLoader(BaseLoader):
    """
    PDF document loader responsible for:
    - Validating PDF files
    - Extracting text
    - Extracting metadata
    - Returning a Document object
    """

    def load(self, file_path: Path) -> Document:
        """
        Load a PDF file and return a Document object.

        Args:
            file_path: Path to the PDF file.

        Returns:
            Document: Parsed document containing text and metadata.
        """

        logger.info(f"Loading PDF: {file_path}")

        self._validate_pdf(file_path)

        text, page_count = self._extract_text(file_path)

        metadata = self._extract_metadata(file_path)

        logger.info(f"Successfully loaded PDF: {file_path.name}")

        return Document(
    filename=file_path.name,
    file_path=file_path,
    text=text,
    page_count=page_count,
    metadata=metadata,
)

    def _validate_pdf(self, file_path: Path) -> None:
        """
        Validate the PDF file.

        Args:
            file_path: Path to the PDF.

        Raises:
            PDFProcessingError: If validation fails.
        """

        if not file_path.exists():
            raise PDFProcessingError(f"File not found: {file_path}")

        if file_path.suffix.lower() != ".pdf":
            raise PDFProcessingError(
                f"Unsupported file type: {file_path.suffix}"
            )

        try:
            with fitz.open(file_path):
                pass

        except Exception as e:
            logger.error(f"Invalid PDF: {e}")
            raise PDFProcessingError("Invalid PDF file.") from e

    def _extract_text(self, file_path: Path) -> tuple[str, int]:
        """
        Extract text from a PDF.

        Args:
            file_path: Path to the PDF.

        Returns:
            tuple[str, int]:
                Extracted text and page count.
        """

        try:
            with fitz.open(file_path) as pdf:

                page_count = pdf.page_count

                logger.debug(f"Pages found: {page_count}")

                pages = []

                for page in pdf:
                    pages.append(page.get_text())

                text = "\n".join(pages)

                return text, page_count

        except Exception as e:
            logger.exception("Failed to extract text from PDF.")
            raise PDFProcessingError(
                "Unable to extract text from PDF."
            ) from e

    def _extract_metadata(self, file_path: Path) -> dict:
        """
        Extract metadata from a PDF.

        Args:
            file_path: Path to the PDF.

        Returns:
            dict: PDF metadata.
        """

        try:
            with fitz.open(file_path) as pdf:

                metadata = pdf.metadata or {}

                return {
                    "title": metadata.get("title"),
                    "author": metadata.get("author"),
                    "subject": metadata.get("subject"),
                    "keywords": metadata.get("keywords"),
                    "creator": metadata.get("creator"),
                    "producer": metadata.get("producer"),
                    "creation_date": metadata.get("creationDate"),
                    "modification_date": metadata.get("modDate"),
                }

        except Exception as e:
            logger.exception("Failed to extract PDF metadata.")
            raise PDFProcessingError(
                "Unable to extract PDF metadata."
            ) from e