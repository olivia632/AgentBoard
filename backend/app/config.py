"""Configuration management for AgentBoard."""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # API Keys
    openai_api_key: str = "sk-placeholder"
    langsmith_api_key: Optional[str] = None
    
    # LangSmith Configuration
    langsmith_project: str = "agentboard"
    enable_langsmith: bool = False
    
    # Server Configuration
    backend_port: int = 8000
    frontend_port: int = 3000
    backend_host: str = "0.0.0.0"
    
    # LLM Configuration
    model: str = "gpt-4"
    temperature: float = 0.7
    max_tokens: int = 4096
    
    # Agent Configuration
    web_search_timeout: int = 10
    max_search_results: int = 5
    
    class Config:
        env_file = ".env"
        case_sensitive = False


def get_settings() -> Settings:
    """Get application settings."""
    return Settings()
