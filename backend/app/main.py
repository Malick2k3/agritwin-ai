from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.db import create_db_and_tables


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    create_db_and_tables()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="AgriTwin AI API",
        version="0.1.0",
        description="Backend API for farmer accounts, farm records, and crop diagnosis.",
        lifespan=lifespan,
    )
    app.include_router(router)
    return app


app = create_app()
