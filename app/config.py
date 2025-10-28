import os
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configuration de l'application"""
    
    # Configuration PostgreSQL
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "chatbot_user")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "chatbot_password")
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "chatbot_db")
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST", "db")
    POSTGRES_PORT: str = os.getenv("POSTGRES_PORT", "5432")
    
    # URL de connexion à la base de données
    DATABASE_URL: str = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    
    # Configuration Ollama
    OLLAMA_HOST: str = os.getenv("OLLAMA_HOST", "localhost")
    OLLAMA_PORT: str = os.getenv("OLLAMA_PORT", "11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3.2")
    
    # Configuration API
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings():
    """Retourne une instance unique des paramètres (singleton)"""
    return Settings()
