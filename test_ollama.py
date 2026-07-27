from src.embeddings.ollama_embeddings import OllamaEmbeddingProvider

provider = OllamaEmbeddingProvider()

vector = provider.embed_text(
    "Artificial Intelligence is transforming education."
)

print(type(vector))
print(vector.shape)
print(vector[:10])