from fastapi import FastAPI
from fastapi.responses import ORJSONResponse

from app.api.router import router
from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        default_response_class=ORJSONResponse,
    )
    app.include_router(router, prefix=settings.api_prefix)
    return app


app = create_app()
