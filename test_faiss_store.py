from pathlib import Path

from src.loaders.pdf_loader import PDFLoader
from src.preprocess.preprocessing import TextPreprocessor
from src.preprocess.chunker import TextChunker

from src.embeddings.ollama_embeddings import OllamaEmbeddingProvider
from src.embeddings.embedding_service import EmbeddingService

from src.vectorstore.faiss_store import FAISSStore


def main():

    loader = PDFLoader()
    document = loader.load(Path("data/uploads/sample.pdf"))

    preprocessor = TextPreprocessor()
    document = preprocessor.preprocess(document)

    chunker = TextChunker()
    chunks = chunker.chunk(document)

    provider = OllamaEmbeddingProvider()

    embedding_service = EmbeddingService(provider)

    chunks = embedding_service.embed_chunks(chunks)

    store = FAISSStore()

    store.add_documents(chunks)

    print(f"\nVectors in index: {store.index.ntotal}")

    query = "Who is the owner of the resume?"

    query_embedding = provider.embed_text(query)

    results = store.search(query_embedding, top_k=2)

    print("\nSearch Results\n")

    for result in results:

        print("=" * 80)
        print(result.chunk_uuid)
        print()
        print(result.text[:400])
        print()


if __name__ == "__main__":
    main()