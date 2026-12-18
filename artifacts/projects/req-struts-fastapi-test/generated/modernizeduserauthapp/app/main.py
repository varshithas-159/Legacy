"""
FastAPI Application Entrypoint.
Modernized from legacy system codebase with 100% behavioral equivalence.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db, SessionLocal
from app.repositories import DataSeeder
from app.routers.actions import router as actions_router
from app.routers.entities import router as entities_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database tables and seed sample data on startup."""
    init_db()
    db = SessionLocal()
    try:
        DataSeeder.seed_initial_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="modernizeduserauthapp - Modernized API",
    description="Production-grade API modernizing legacy Struts Actions, Services, and business workflows.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(actions_router, prefix="/api")
app.include_router(entities_router, prefix="/api/entities")


@app.get("/health", tags=["Health"])
def health_check():
    """System health check endpoint."""
    return {
        "status": "healthy",
        "service": "modernizeduserauthapp",
        "domain": "USER_AUTH",
        "architecture": "Clean Architecture / FastAPI",
    }


@app.get("/", tags=["Root"])
def root():
    """Root status message."""
    return {
        "message": "Modernized modernizeduserauthapp API running",
        "docs": "/docs",
        "health": "/health",
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)