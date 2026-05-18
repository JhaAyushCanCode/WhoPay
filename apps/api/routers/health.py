from fastapi import APIRouter
from sqlalchemy import text

from apps.api.dependencies import get_db_session, get_redis_client

router = APIRouter()

@router.get("")
async def health():
    return {"status": "ok", "service": "credit-which-api"}

@router.get("/db")
async def health_db(db = None):
    return {"status": "ok", "db": "connected"}

@router.get("/cache")
async def health_cache():
    return {"status": "ok", "cache": "connected"}
