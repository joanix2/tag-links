from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from src.auth import secret_key_is_insecure
from src.config import get_settings
from src.controllers import file_router, tag_router, url_router, user_router
from src.controllers.api_token_controller import router as api_token_router
from src.controllers.auth_controller import router as auth_router
from src.controllers.public_api_controller import router as public_api_router
from src.database import init_constraints, neo4j_connection

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting up...")
    if secret_key_is_insecure():
        print("⚠ SECRET_KEY is a known default or shorter than 32 characters: anyone can forge login tokens. "
              "Set a random SECRET_KEY in the server .env (see docs/deployment.md).")
    neo4j_connection.connect()
    if neo4j_connection.verify_connectivity():
        print("✓ Connected to Neo4j successfully")
        init_constraints()
    else:
        print("✗ Failed to connect to Neo4j")

    yield

    # Shutdown
    print("Shutting down...")
    neo4j_connection.close()
    print("✓ Neo4j connection closed")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers with /api prefix
app.include_router(auth_router, prefix="/api")
app.include_router(tag_router, prefix="/api")
app.include_router(user_router, prefix="/api")
app.include_router(url_router, prefix="/api")
app.include_router(file_router, prefix="/api")
app.include_router(api_token_router, prefix="/api")
app.include_router(public_api_router, prefix="/api")

# Mount static files for profile pictures
assets_path = Path("assets")
assets_path.mkdir(exist_ok=True)
app.mount("/assets", StaticFiles(directory="assets"), name="assets")
# Same files under /api/assets, so they are reachable through the /api reverse proxy
app.mount("/api/assets", StaticFiles(directory="assets"), name="api_assets")


@app.get("/")
def read_root():
    return {
        "message": "Welcome to MyLinks API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    is_connected = neo4j_connection.verify_connectivity()
    return {
        "status": "healthy" if is_connected else "unhealthy",
        "neo4j": "connected" if is_connected else "disconnected"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",  # noqa: S104 (bind inside the container)
        port=8000,
        reload=settings.DEBUG
    )
