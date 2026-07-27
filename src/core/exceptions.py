class DocMindError(Exception):
    """Base exception for DocMind AI."""


class ConfigurationError(DocMindError):
    """Raised when application configuration is invalid."""


class StartupError(DocMindError):
    """Raised when application startup validation fails."""


class PDFProcessingError(DocMindError):
    """Raised when PDF processing fails."""


class EmbeddingError(DocMindError):
    """Raised when embedding generation fails."""


class VectorStoreError(DocMindError):
    """Raised when vector database operations fail."""


class RetrievalError(DocMindError):
    """Raised when retrieval fails."""


class LLMError(DocMindError):
    """Raised when LLM inference fails."""