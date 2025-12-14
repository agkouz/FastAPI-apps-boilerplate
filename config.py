"""
Application configuration using Pydantic Settings
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    app_name: str = "FastAPI Apps Architecture"
    app_version: str = "1.0.0"
    debug: bool = True
    
    database_url: str = "sqlite:///./fastapi_apps.db"
    
    # Business rules
    max_order_quantity: int = 1000
    min_order_value: float = 1.0
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
