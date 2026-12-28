"""FastAPI application entry point."""

from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI

from app.api.wishlists import router as wishlists_router
from app.database.connection import Base, engine
from app.models.wishlist import Wishlist  # noqa: F401 - registers model metadata


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Create any missing local tables when the application starts."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="COMP 490 Software Engineering Project",
    lifespan=lifespan,
)
app.include_router(wishlists_router)


@app.get("/")
def root() -> dict[str, str]:
    """Welcome users and point them to the starter's useful endpoints."""
    return {
        "message": "Welcome to the COMP 490 Software Engineering Project",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the basic application health status."""
    return {"status": "ok"}