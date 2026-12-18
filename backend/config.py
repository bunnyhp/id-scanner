"""
Configuration settings for the ID Scanning System
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""
    
    # Database
    DATABASE_URL: str = "sqlite:///./hotel_security.db"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ENCRYPTION_KEY: str = "your-32-character-encryption-key!!"
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "ID Scanning System"
    VERSION: str = "1.0.0"
    
    # Blacklist API
    BLACKLIST_API_URL: Optional[str] = None
    BLACKLIST_API_KEY: Optional[str] = None
    
    # File Upload
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: list = [".jpg", ".jpeg", ".png", ".pdf"]
    UPLOAD_DIR: str = "uploads"
    
    # OCR Settings
    TESSERACT_CMD: Optional[str] = None  # Auto-detect if None
    OCR_LANGUAGES: str = "eng"
    
    # Security Features
    ENABLE_FACE_RECOGNITION: bool = False
    ENABLE_DOCUMENT_VALIDATION: bool = True
    ENABLE_BLACKLIST_CHECK: bool = True
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

