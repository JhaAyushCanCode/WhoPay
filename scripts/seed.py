import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from apps.api.models import Base, Card, Offer
from apps.api.config import get_settings

settings = get_settings()

async def seed():
    engine = create_async_engine(settings.postgres_url)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Database seeded / tables created")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(seed())
