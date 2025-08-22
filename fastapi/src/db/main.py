from sqlalchemy.ext.asyncio import create_async_engine
from src.config import config

engine = create_async_engine(
    config.DATABASE_URL,
    echo=True,
)