from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from apps.api.config import get_settings
from apps.api.middleware import RequestLoggingMiddleware, RateLimitMiddleware
from apps.api.exception_handlers import register_exception_handlers
from apps.api.routers import auth, profile, recommend, cards, offers, simulate, health, feedback

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    from apps.api.models import Base
    from apps.api.dependencies import engine
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown
    await engine.dispose()

def create_app() -> FastAPI:
    app = FastAPI(
        title="Credit-Which API",
        description="AI Decision Intelligence for Credit Card Optimization",
        version="0.1.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "https://credit-which.vercel.app"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(RequestLoggingMiddleware)
    app.add_middleware(RateLimitMiddleware)

    register_exception_handlers(app)

    app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
    app.include_router(profile.router, prefix="/api/v1/profile", tags=["Profile"])
    app.include_router(recommend.router, prefix="/api/v1/recommend", tags=["Recommend"])
    app.include_router(simulate.router, prefix="/api/v1/simulate", tags=["Simulate"])
    app.include_router(cards.router, prefix="/api/v1/cards", tags=["Cards"])
    app.include_router(offers.router, prefix="/api/v1/offers", tags=["Offers"])
    app.include_router(feedback.router, prefix="/api/v1/feedback", tags=["Feedback"])
    app.include_router(health.router, prefix="/api/v1/health", tags=["Health"])

    @app.get("/")
    async def root():
        return {"message": "Credit-Which Decision Intelligence API", "version": "0.1.0"}

    return app

app = create_app()
