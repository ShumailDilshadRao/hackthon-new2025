from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:password@localhost/dbname"
    QDRANT_URL: str = "your_qdrant_cloud_url"
    QDRANT_API_KEY: str = "your_qdrant_api_key"
    OPENAI_API_KEY: str = "your_openai_api_key"
    SECRET_KEY: str = "your_secret_key_for_auth"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()