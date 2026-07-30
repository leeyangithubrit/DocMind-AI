from pathlib import Path

from src.embeddings.embedding_service import EmbeddingService
from src.embeddings.ollama_embeddings import OllamaEmbeddingProvider

from src.loaders.pdf_loader import PDFLoader

from src.preprocess.chunker import TextChunker
from src.preprocess.preprocessing import TextPreprocessor

from src.retrieval.retriever import SemanticRetriever

from src.vectorstore.faiss_store import FAISSStore


def main():

    # --------------------------
    # Load document
    # --------------------------

    loader = PDFLoader()

    document = loader.load(
        Path("data/uploads/sample.pdf")
    )

    # --------------------------
    # Preprocess
    # --------------------------

    preprocessor = TextPreprocessor()

    document = preprocessor.preprocess(document)

    # --------------------------
    # Chunk
    # --------------------------

    chunker = TextChunker()

    chunks = chunker.chunk(document)

    # --------------------------
    # Embeddings
    # --------------------------

    provider = OllamaEmbeddingProvider()

    embedding_service = EmbeddingService(provider)

    chunks = embedding_service.embed_chunks(chunks)

    # --------------------------
    # Vector Store
    # --------------------------

    store = FAISSStore()

    store.add_documents(chunks)

    # --------------------------
    # Retriever
    # --------------------------

    retriever = SemanticRetriever(
        embedding_provider=provider,
        vector_store=store,
    )

    # --------------------------
    # Ask Question
    # --------------------------

    question = "Who is the owner of this resume?"

    results = retriever.retrieve(
        question,
        top_k=3,
    )

    print("\n")
    print("=" * 80)
    print("QUESTION")
    print("=" * 80)
    print(question)

    print("\n")
    print("=" * 80)
    print("RETRIEVED CHUNKS")
    print("=" * 80)

    for i, chunk in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("-" * 80)

        print(f"UUID: {chunk.chunk_uuid}")
        print(f"Source: {chunk.source_document}")

        print()

        print(chunk.text[:500])

        print()


if __name__ == "__main__":
    main()