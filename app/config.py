from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    app_host: str = Field("0.0.0.0", env="APP_HOST")
    app_port: int = Field(8000, env="APP_PORT")
    log_level: str = Field("INFO", env="LOG_LEVEL")
    data_dir: str = Field("data", env="DATA_DIR")
    db_url: str = Field("sqlite+aiosqlite:///./voice_data.db", env="DATABASE_URL")

    # thresholds
    negative_threshold: float = Field(0.6, env="NEGATIVE_THRESHOLD")  # probability threshold
    escalate_keywords: str = Field("angry,not working,refund,cancel,upset,complain", env="ESCALATE_KEYWORDS")

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
