from __future__ import annotations

import datetime as dt
import hashlib
import uuid

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.redis import rate_limit
from app.core.security import signer
from app.models.user import MemberProfile, User, VerificationToken


async def request_code(session: AsyncSession, destination: str, channel: str) -> None:
    allow = await rate_limit(
        key=f"auth:{destination}",
        limit=settings.rate_limit_request_code,
        window=settings.rate_limit_window_seconds,
    )
    if not allow:
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="Rate limit exceeded")

    user = await session.scalar(
        select(User).where((User.phone_number == destination) | (User.email == destination))
    )
    if not user:
        user = User(
            login_type=channel,
            phone_number=destination if channel == "sms" else None,
            email=destination if channel == "email" else None,
        )
        session.add(user)
        await session.flush()
        profile = MemberProfile(
            user_id=user.id,
            display_name="",
            birth_year=2000,
            city_id=1,
            interests_completed=False,
        )
        session.add(profile)
        await session.flush()

    code = str(uuid.uuid4())[:6]
    hashed = hashlib.sha256(code.encode()).hexdigest()

    token = VerificationToken(
        user_id=user.id,
        channel=channel,
        destination=destination,
        code_hash=hashed,
        expires_at=dt.datetime.utcnow() + dt.timedelta(minutes=10),
    )
    session.merge(token)
    await session.commit()

    print(f"[MockNotification] verification code {code} -> {destination}")


async def verify_code(session: AsyncSession, destination: str, channel: str, code: str) -> tuple[str, str]:
    token = await session.scalar(
        select(VerificationToken).where(
            VerificationToken.destination == destination,
            VerificationToken.channel == channel,
        )
    )
    if not token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Verification pending")
    if token.expires_at < dt.datetime.utcnow():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Code expired")
    if token.attempts >= token.max_attempts:
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="Too many attempts")

    hashed = hashlib.sha256(code.encode()).hexdigest()
    if hashed != token.code_hash:
        token.attempts += 1
        await session.commit()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid code")

    user = await session.get(User, token.user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User missing")

    user.is_verified = True
    user.last_login_at = dt.datetime.utcnow()
    await session.delete(token)
    await session.commit()

    access = signer.encode(str(user.id), settings.jwt_access_exp_minutes)
    refresh = signer.encode(str(user.id), settings.jwt_refresh_exp_minutes, scopes=["refresh"])
    return access, refresh
