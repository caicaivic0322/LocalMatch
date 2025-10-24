from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user
from app.db.session import get_session
from app.schemas.match import LikeRequest, MatchSummary
from app.services import interaction as interaction_service

router = APIRouter()


@router.post("/match/like")
async def like(
    payload: LikeRequest,
    session: AsyncSession = Depends(get_session),
    current_user=Depends(get_current_user),
) -> dict[str, str]:
    if payload.target_user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot like yourself")
    match = await interaction_service.record_interaction(session, current_user.id, payload.target_user_id, payload.action)
    return {"status": "matched" if match else "recorded"}


@router.get("/match/list", response_model=list[MatchSummary])
async def list_matches(
    session: AsyncSession = Depends(get_session),
    current_user=Depends(get_current_user),
) -> list[MatchSummary]:
    # Simplified placeholder until repository implemented
    return []
