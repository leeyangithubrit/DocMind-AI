from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "DocMind AI"

    LOG_LEVEL: str = "INFO"

    OLLAMA_MODEL: str = "llama3.2:3b"

    EMBEDDING_MODEL: str = (
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    VECTOR_DB_PATH: str = "vector_db"

    UPLOAD_FOLDER: str = "data/uploads"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()