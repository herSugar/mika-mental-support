from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
from pathlib import Path

class Settings(BaseSettings):
    # App
    APP_NAME: str = "MIKA Mental Support Bot"
    DEBUG: bool = True
    
    # MongoDB
    MONGODB_URI: str = "mongodb://localhost:27017/mika_db"
    DATABASE_NAME: str = "mika_db"
    
    # JWT
    SECRET_KEY: str = "your-super-secret-jwt-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Gemini AI
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.0-flash-exp"
    
    # ElevenLabs
    ELEVENLABS_API_KEY: str = ""
    ELEVENLABS_VOICE_ID: str = "21m00Tcm4TlvDq8ikWAM"
    
    # CORS - Single string that we'll split
    CORS_ORIGINS: str = "http://localhost:5173"
    
    # Crisis Keywords (Indonesian)
    CRISIS_KEYWORDS: List[str] = [
        "bunuh diri",
        "ingin mati",
        "ingin bunuh diri",
        "rasanya ingin bunuh diri",
        "rasanya ingin mati",
        "mengakhiri hidup",
        "tidak ingin hidup",
        "lebih baik mati",
        "ingin mengakhiri",
        "sudah tidak kuat",
        "tidak tahan lagi"
    ]
    
    # Voice Recording
    MAX_RECORDING_DURATION: int = 120  # seconds
    SILENCE_THRESHOLD: int = 8  # seconds
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert CORS_ORIGINS string to list"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
    
    @property
    def BASE_DIR(self) -> Path:
        return Path(__file__).resolve().parent.parent
    
    @property
    def PDF_DIR(self) -> Path:
        return self.BASE_DIR / "data" / "pdfs"
    
    @property
    def CHROMA_DIR(self) -> Path:
        return self.BASE_DIR / "data" / "chroma_db"

settings = Settings()

# Create directories if they don't exist
settings.PDF_DIR.mkdir(parents=True, exist_ok=True)
settings.CHROMA_DIR.mkdir(parents=True, exist_ok=True)