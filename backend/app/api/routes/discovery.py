from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user
from app.db.session import get_session
from app.schemas.discovery import DiscoveryFeed
from app.services import discovery as discovery_service

router = APIRouter()


@router.get("/discovery/feed", response_model=DiscoveryFeed)
async def feed(
    session: AsyncSession = Depends(get_session),
    current_user=Depends(get_current_user),
) -> DiscoveryFeed:
    return await discovery_service.load_feed(session, current_user.id)
