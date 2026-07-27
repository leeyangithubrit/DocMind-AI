from pathlib import Path

from config.constants import (
    DATA_DIR,
    LOG_DIR,
    PROCESSED_DIR,
    UPLOAD_DIR,
    VECTOR_DB_DIR,
)
from config.logger import logger


REQUIRED_DIRECTORIES = [
    DATA_DIR,
    UPLOAD_DIR,
    PROCESSED_DIR,
    VECTOR_DB_DIR,
    LOG_DIR,
]


def initialize_application() -> None:
    """
    Prepare the application before Streamlit starts.
    """

    logger.info("Initializing application...")

    for directory in REQUIRED_DIRECTORIES:
        Path(directory).mkdir(parents=True, exist_ok=True)
        logger.debug(f"Verified directory: {directory}")

    logger.info("Application initialization completed.")