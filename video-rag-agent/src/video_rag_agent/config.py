"""Configuration settings for the Video RAG Agent."""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseSettings):
    """Application settings."""
    
    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore", 
        env_file_encoding="utf-8"
    )

    # Anthropic API Configuration
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    
    # MCP Server Configuration
    MCP_SERVER_URL: str = os.getenv("MCP_SERVER_URL", "http://localhost:9090")
    
    # Opik Configuration
    OPIK_API_KEY: str = os.getenv("OPIK_API_KEY", "")
    OPIK_WORKSPACE: str = os.getenv("OPIK_WORKSPACE", "")
    OPIK_PROJECT: str = os.getenv("OPIK_PROJECT", "")
    
    # Streamlit Configuration
    STREAMLIT_SERVER_PORT: int = int(os.getenv("STREAMLIT_SERVER_PORT", "8501"))
    STREAMLIT_SERVER_ADDRESS: str = os.getenv("STREAMLIT_SERVER_ADDRESS", "0.0.0.0")
    
    # Video Processing Configuration
    SHARED_MEDIA_PATH: str = os.getenv("SHARED_MEDIA_PATH", "./shared_media")
    MAX_VIDEO_SIZE_MB: int = int(os.getenv("MAX_VIDEO_SIZE_MB", "100"))
    
    # Agent Configuration
    MAX_CONVERSATION_HISTORY: int = 10
    DEFAULT_VIDEO_PATH: str = ""
    
    # LangGraph Configuration
    MAX_ITERATIONS: int = 10
    RECURSION_LIMIT: int = 25


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Get the application settings."""
    return Settings()
