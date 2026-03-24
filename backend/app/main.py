from fastapi import FastAPI

from app.api.routes import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="AgriTwin AI API",
        version="0.1.0",
        description="Backend API for farmer accounts, farm records, and crop diagnosis.",
    )
    app.include_router(router)
    return app


app = create_app()
