from fastapi import APIRouter

from app.auth.router import router as auth_router
from app.core.config import settings

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "ok",
        "version": settings.app_version,
    }


router.include_router(auth_router)