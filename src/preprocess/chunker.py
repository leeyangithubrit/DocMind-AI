from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.logger import logger
from src.domain.chunk import DocumentChunk
from src.loaders.document import Document


class TextChunker:
    """
    Production-grade document chunker using
    RecursiveCharacterTextSplitter.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                "! ",
                "? ",
                " ",
                "",
            ],
        )

    def chunk(
        self,
        document: Document,
    ) -> list[DocumentChunk]:
        """
        Split a document into semantic chunks.
        """

        logger.info(f"Chunking document: {document.filename}")

        texts = self.splitter.split_text(document.text)

        chunks: list[DocumentChunk] = []

        for index, text in enumerate(texts, start=1):
            chunks.append(
                DocumentChunk(
                    chunk_id=index,
                    text=text,
                    source_document=document.filename,
                    metadata=document.metadata.copy(),
                )
            )

        logger.info(f"Created {len(chunks)} chunks.")

        return chunks