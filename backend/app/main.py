from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.api.routes import health, auth, profile, discovery, match, messages, media
from app.core.config import settings
from app.observability import setup_observability


class RequestIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("x-request-id") or settings.request_id_factory()
        response: Response = await call_next(request)
        response.headers["x-request-id"] = request_id
        return response


def create_app() -> FastAPI:
    setup_observability()

    app = FastAPI(title="LocalMatch API", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(RequestIdMiddleware)
    if settings.allowed_hosts:
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.allowed_hosts)

    app.include_router(health.router, prefix="/api/v1")
    app.include_router(auth.router, prefix="/api/v1")
    app.include_router(profile.router, prefix="/api/v1", tags=["profile"])
    app.include_router(discovery.router, prefix="/api/v1", tags=["discovery"])
    app.include_router(match.router, prefix="/api/v1", tags=["match"])
    app.include_router(messages.router, prefix="/api/v1", tags=["messages"])
    app.include_router(media.router, prefix="/api/v1", tags=["media"])

    return app


app = create_app()
