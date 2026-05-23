from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    # =====================================
    # APP
    # =====================================

    APP_NAME: str = "DELBot"

    DEBUG: bool = True

    # =====================================
    # DATABASE
    # =====================================

    POSTGRES_URL: str = (
        "postgresql://delbot:delbot123@localhost:5432/delbot_db"
    )

    REDIS_URL: str = (
        "redis://localhost:6379"
    )

    QDRANT_URL: str = (
        "http://localhost:6333"
    )

    # =====================================
    # MINIO
    # =====================================

    MINIO_ENDPOINT: str = (
        "localhost:9000"
    )

    MINIO_ACCESS_KEY: str = (
        "admin"
    )

    MINIO_SECRET_KEY: str = (
        "password123"
    )

    # =====================================
    # RAG
    # =====================================

    MAX_VECTOR_RESULTS: int = 10

    MAX_CONTEXT_RESULTS: int = 3

    MIN_RETRIEVAL_SCORE: float = 0.55

    MIN_FINAL_SCORE: float = 0.25

    MIN_NEIGHBOR_SIMILARITY: float = 0.45

    ENABLE_HALLUCINATION_GUARD: bool = True

    # =====================================
    # LLM
    # =====================================

    DEFAULT_TEMPERATURE: float = 0.1

    DEFAULT_MAX_TOKENS: int = 1024

    # =====================================
    # MEMORY
    # =====================================

    MAX_MEMORY_MESSAGES: int = 10


settings = Settings()