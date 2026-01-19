"""
Application Configuration
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    server_host: str = "0.0.0.0"
    server_port: int = 8080
    app_name: str = "addressbook-api"
    app_version: str = "1.0.0"
    
    model_config = SettingsConfigDict(
        env_prefix="",
        case_sensitive=False
    )


settings = Settings()
