from pathlib import Path

from src.loaders.pdf_loader import PDFLoader
from src.preprocess.chunker import TextChunker
from src.preprocess.preprocessing import TextPreprocessor


def main():

    loader = PDFLoader()

    document = loader.load(
        Path("data/uploads/sample.pdf")
    )

    preprocessor = TextPreprocessor()

    document = preprocessor.preprocess(document)

    chunker = TextChunker()

    chunks = chunker.chunk(document)

    print("\n")
    print("=" * 100)
    print(f"Document : {document.filename}")
    print(f"Chunks   : {len(chunks)}")
    print("=" * 100)

    for chunk in chunks:

        print()

        print(f"Chunk ID  : {chunk.chunk_id}")
        print(f"Chunk UUID  : {chunk.chunk_uuid}")
        print(f"Length    : {len(chunk.text)}")
        print(f"Source    : {chunk.source_document}")

        print("-" * 100)

        print(chunk.text)

        print("-" * 100)


if __name__ == "__main__":
    main()