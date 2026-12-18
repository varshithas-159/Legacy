"""FastAPI application entry point."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.routers.entities import router as entities_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="legacy_java_repo", version="1.0.0", lifespan=lifespan)
app.include_router(entities_router, prefix="/api")


@app.get("/health", tags=["Health"])
def health() -> dict:
    return {"status": "ok"}