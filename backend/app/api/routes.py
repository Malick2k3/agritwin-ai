from fastapi import APIRouter

from app.api.auth import router as auth_router
from app.api.diagnosis import router as diagnosis_router
from app.api.farms import router as farms_router
from app.core.config import get_settings

router = APIRouter()
router.include_router(auth_router, prefix="/auth", tags=["auth"])
router.include_router(diagnosis_router, prefix="/diagnosis", tags=["diagnosis"])
router.include_router(farms_router, prefix="/farms", tags=["farms"])


@router.get("/health")
def health_check() -> dict[str, str]:
    settings = get_settings()
    return {
        "status": "ok",
        "app": settings.app_name,
        "env": settings.app_env,
        "model_version": settings.model_version,
    }
