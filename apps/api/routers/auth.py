from fastapi import APIRouter, HTTPException, status
from jose import jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta

from apps.api.schemas.auth import RegisterRequest, LoginRequest, AuthResponse
from apps.api.config import get_settings

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
settings = get_settings()

# In-memory store for MVP; replace with DB in production
_USERS = {}

def _hash(password: str) -> str:
    return pwd_context.hash(password)

def _verify(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def _create_token(user_id: str, email: str) -> str:
    exp = datetime.utcnow() + timedelta(days=7)
    return jwt.encode({"sub": user_id, "email": email, "exp": exp}, settings.jwt_secret, algorithm=settings.jwt_algorithm)

@router.post("/register", response_model=AuthResponse)
async def register(req: RegisterRequest):
    if req.email in _USERS:
        raise HTTPException(status_code=400, detail="Email already registered")
    user_id = f"user_{len(_USERS)+1}"
    _USERS[req.email] = {"user_id": user_id, "password_hash": _hash(req.password), "email": req.email}
    token = _create_token(user_id, req.email)
    return AuthResponse(user_id=user_id, token=token, email=req.email)

@router.post("/login", response_model=AuthResponse)
async def login(req: LoginRequest):
    user = _USERS.get(req.email)
    if not user or not _verify(req.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = _create_token(user["user_id"], req.email)
    return AuthResponse(user_id=user["user_id"], token=token, email=req.email)

@router.get("/me")
async def me(user: dict = None):
    return user or {"message": "dev mode"}
