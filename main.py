from fastapi import FastAPI
from contextlib import asynccontextmanager
from controllers.event_controller import router as event_router
from infrastructure.database.clickhouse import init_clickhouse, close_clickhouse

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting up...")
    await init_clickhouse()
    yield
    # Shutdown
    print("🛑 Shutting down...")
    await close_clickhouse()

app = FastAPI(
    title="FastAPI + ClickHouse API",
    lifespan=lifespan  # Make sure this is here!
)

app.include_router(event_router, prefix="/api/v1", tags=["events"])

@app.get("/health")
async def health():
    return {"status": "healthy"}