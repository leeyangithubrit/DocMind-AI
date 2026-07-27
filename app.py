import streamlit as st

from config.config import settings
from config.logger import logger
from src.core.startup import initialize_application

initialize_application()

logger.info("Application Started")

st.set_page_config(
    page_title=settings.APP_NAME,
    layout="wide",
)

st.title(settings.APP_NAME)

st.success("Application Started Successfully")