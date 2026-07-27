from pathlib import Path

from src.loaders.pdf_loader import PDFLoader
from src.preprocess.preprocessing import TextPreprocessor
from src.preprocess.chunker import TextChunker

from src.embeddings.ollama_embeddings import OllamaEmbeddingProvider
from src.embeddings.embedding_service import EmbeddingService


def main():

    loader = PDFLoader()
    document = loader.load(Path("data/uploads/sample.pdf"))

    preprocessor = TextPreprocessor()
    document = preprocessor.preprocess(document)

    chunker = TextChunker()
    chunks = chunker.chunk(document)

    provider = OllamaEmbeddingProvider()

    service = EmbeddingService(provider)

    chunks = service.embed_chunks(chunks)

    print()

    for chunk in chunks:

        print("=" * 80)

        print(f"Chunk ID     : {chunk.chunk_id}")
        print(f"Chunk UUID   : {chunk.chunk_uuid}")
        print(f"Vector Shape : {chunk.embedding.shape}")

        print("First 5 Values:")

        print(chunk.embedding[:5])


if __name__ == "__main__":
    main()