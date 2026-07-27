from pathlib import Path

# Project Root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Data Directories
DATA_DIR = PROJECT_ROOT / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
PROCESSED_DIR = DATA_DIR / "processed"

# Vector Store
VECTOR_DB_DIR = PROJECT_ROOT / "vector_db"

# Log Directory
LOG_DIR = PROJECT_ROOT / "logs"

# Default Models
DEFAULT_LLM_MODEL = "llama3.2:3b"
DEFAULT_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Chunk Settings
DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 200

# Supported File Types
SUPPORTED_EXTENSIONS = [".pdf"]