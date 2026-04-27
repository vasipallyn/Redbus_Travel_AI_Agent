from langchain_community.utilities import GoogleSerperAPIWrapper
import os
from src.config.config import SERPER_API_KEY
from src.utils import custom_exception
from src.utils.logger import get_logger

logger = get_logger(__name__)

def google_serper_search_tool(query: str) -> str:
    """Performs a Google Serper search and returns the results as a string. """
    try:
        logger.info(f"Performing Google Serper Search for query:{query}")
    except Exception as e:
        logger.error(f"Error occured during Google Serper Search for query:{query} with error{str(e)}")
        raise custom_exception("Error occured during Google Serper Search for query",e)