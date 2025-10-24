from __future__ import annotations

import datetime as dt
import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.match import LikeAction, Match, MatchState
from app.models.user import MemberProfile


async def record_interaction(
    session: AsyncSession,
    actor_id: uuid.UUID,
    target_id: uuid.UUID,
    action: str,
) -> Match | None:
    session.add(
        LikeAction(
            actor_user_id=actor_id,
            target_user_id=target_id,
            action=action,
            source_feed="default",
        )
    )
    await session.flush()

    if action != "like":
        await session.commit()
        return None

    reciprocal = await session.scalar(
        select(LikeAction).where(
            LikeAction.actor_user_id == target_id,
            LikeAction.target_user_id == actor_id,
            LikeAction.action == "like",
        )
    )
    if not reciprocal:
        await session.commit()
        return None

    match = Match(user_a_id=actor_id, user_b_id=target_id, state=MatchState.active)
    session.add(match)
    await session.flush()
    await session.commit()
    return match
