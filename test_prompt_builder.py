from pathlib import Path

from src.embeddings.embedding_service import EmbeddingService
from src.embeddings.ollama_embeddings import OllamaEmbeddingProvider
from src.loaders.pdf_loader import PDFLoader
from src.preprocess.preprocessing import TextPreprocessor
from src.preprocess.chunker import TextChunker
from src.vectorstore.faiss_store import FAISSStore
from src.retrieval.retriever import SemanticRetriever
from src.prompt.prompt_builder import PromptBuilder


def main():
    # ----------------------------------------
    # Load PDF
    # ----------------------------------------
    loader = PDFLoader()

    document = loader.load(
        Path("data/uploads/sample.pdf")
    )

    # ----------------------------------------
    # Preprocess
    # ----------------------------------------
    preprocessor = TextPreprocessor()

    document = preprocessor.preprocess(document)

    # ----------------------------------------
    # Chunk
    # ----------------------------------------
    chunker = TextChunker()

    chunks = chunker.chunk(document)

    # ----------------------------------------
    # Embeddings
    # ----------------------------------------
    provider = OllamaEmbeddingProvider()

    embedding_service = EmbeddingService(provider)

    chunks = embedding_service.embed_chunks(chunks)

    # ----------------------------------------
    # Vector Store
    # ----------------------------------------
    vector_store = FAISSStore()

    vector_store.add_documents(chunks)

    # ----------------------------------------
    # Retriever
    # ----------------------------------------
    retriever = SemanticRetriever(
        embedding_provider=provider,
        vector_store=vector_store,
    )

    question = "Who is the owner of this resume?"

    retrieved_chunks = retriever.retrieve(
        question,
        top_k=3,
    )

    # ----------------------------------------
    # Prompt Builder
    # ----------------------------------------
    prompt_builder = PromptBuilder()

    prompt = prompt_builder.build_prompt(
        question=question,
        chunks=retrieved_chunks,
    )

    # ----------------------------------------
    # Display Prompt
    # ----------------------------------------
    print("\n")
    print("=" * 100)
    print("FINAL PROMPT")
    print("=" * 100)
    print(prompt)
    print("=" * 100)


if __name__ == "__main__":
    main()