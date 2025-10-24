from __future__ import annotations

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import signer
from app.db.session import get_session
from app.models.user import User

reuseable_oauth = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/verify-code")


async def get_current_user(
    token: str = Depends(reuseable_oauth),
    session: AsyncSession = Depends(get_session),
) -> User:
    payload = signer.decode(token)
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = await session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    if not user.is_verified:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User not verified")
    return user
