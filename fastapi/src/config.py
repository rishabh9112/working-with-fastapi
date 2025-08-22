# inside src/config.py
import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://neondb_owner:npg_LgvIo41QKsWl@ep-long-rice-a1gzl47c-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(__file__), ".env"),
        extra="ignore"
    )


config = Settings()

