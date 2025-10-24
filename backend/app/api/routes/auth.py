from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import reuseable_oauth
from app.db.session import get_session
from app.schemas.user import TokenResponse, VerificationConfirm, VerificationRequest
from app.services import auth as auth_service

router = APIRouter(tags=["auth"])


@router.post("/auth/request-code", status_code=202)
async def request_code(payload: VerificationRequest, session: AsyncSession = Depends(get_session)) -> dict[str, str]:
    await auth_service.request_code(session, payload.destination, payload.channel)
    return {"status": "sent"}


@router.post("/auth/verify-code", response_model=TokenResponse)
async def verify(payload: VerificationConfirm, session: AsyncSession = Depends(get_session)) -> TokenResponse:
    access, refresh = await auth_service.verify_code(session, payload.destination, payload.channel, payload.code)
    return TokenResponse(access_token=access, refresh_token=refresh)
