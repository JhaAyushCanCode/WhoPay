from typing import AsyncGenerator
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from redis.asyncio import Redis
from neo4j import AsyncGraphDatabase
from qdrant_client import AsyncQdrantClient

from apps.api.config import get_settings

settings = get_settings()
engine = create_async_engine(settings.postgres_url, echo=False, future=True)
security = HTTPBearer()

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    from sqlalchemy.orm import sessionmaker
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with async_session() as session:
        yield session

async def get_redis_client() -> Redis:
    return Redis.from_url(settings.redis_url, decode_responses=True)

async def get_neo4j_session():
    driver = AsyncGraphDatabase.driver(settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password))
    async with driver.session() as session:
        yield session
    await driver.close()

async def get_qdrant_client() -> AsyncQdrantClient:
    return AsyncQdrantClient(url=settings.qdrant_url, api_key=settings.qdrant_api_key or None)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    from jose import jwt, JWTError
    token = credentials.credentials
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return {"user_id": user_id, "email": payload.get("email")}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
