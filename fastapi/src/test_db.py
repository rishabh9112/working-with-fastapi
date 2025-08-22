import asyncio
from sqlalchemy.ext.asyncio import create_async_engine

DATABASE_URL = 'postgresql+asyncpg://neondb_owner:npg_LgvIo41QKsWl@ep-long-rice-a1gzl47c-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'
async def test_connection():
    engine = create_async_engine(DATABASE_URL, echo=True)
    async with engine.connect() as conn:
        result = await conn.execute("SELECT version();")
        print(await result.fetchone())

asyncio.run(test_connection())