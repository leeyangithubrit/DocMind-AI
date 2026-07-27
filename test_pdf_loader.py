from pathlib import Path

from src.loaders.pdf_loader import PDFLoader

loader = PDFLoader()

document = loader.load(Path("data/uploads/sample.pdf"))

print("Filename:", document.filename)
print("Pages:", document.page_count)
print("Metadata:", document.metadata)
print("Text Length:", len(document.text))
print("Path:", document.file_path)

print("\nFirst 500 characters:\n")
print(document.text[:500])