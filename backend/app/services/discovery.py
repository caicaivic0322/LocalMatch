from __future__ import annotations

import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.match import Block
from app.models.user import MemberInterest, MemberProfile, User
from app.schemas.discovery import DiscoveryCard, DiscoveryFeed

DEFAULT_WEIGHTS = {
    "geo": 0.4,
    "interest": 0.4,
    "persona": 0.2,
}


async def load_feed(session: AsyncSession, user_id: uuid.UUID, limit: int = 20) -> DiscoveryFeed:
    profile = await session.get(MemberProfile, user_id)
    if not profile:
        return DiscoveryFeed(items=[])

    candidates_stmt = (
        select(MemberProfile, User)
        .join(User, MemberProfile.user_id == User.id)
        .where(MemberProfile.user_id != user_id)
        .limit(limit * 3)
    )
    result = await session.execute(candidates_stmt)

    items: list[DiscoveryCard] = []
    for candidate_profile, candidate_user in result:
        if candidate_user.status != "active" or not candidate_user.is_verified:
            continue

        distance_score = 1.0 if candidate_profile.city_id == profile.city_id else 0.3

        overlap_stmt = (
            select(func.count(MemberInterest.id))
            .where(MemberInterest.user_id == profile.user_id)
            .where(
                MemberInterest.tag_id.in_(
                    select(MemberInterest.tag_id).where(MemberInterest.user_id == candidate_profile.user_id)
                )
            )
        )
        overlap = (await session.execute(overlap_stmt)).scalar_one()
        total = max(len(profile.interests), 1)
        interest_score = overlap / total

        persona_score = 1 - abs(candidate_profile.persona_score - profile.persona_score) / 100

        score = (
            DEFAULT_WEIGHTS["geo"] * distance_score
            + DEFAULT_WEIGHTS["interest"] * interest_score
            + DEFAULT_WEIGHTS["persona"] * persona_score
        )

        items.append(
            DiscoveryCard(
                user_id=candidate_profile.user_id,
                display_name=candidate_profile.display_name or "匿名",
                city=str(candidate_profile.city_id),
                match_score=round(score, 3),
                interests=[getattr(mi.tag, 'label', '') for mi in candidate_profile.interests if mi.tag],
                avatar_url=None,
            )
        )

    items.sort(key=lambda card: card.match_score, reverse=True)
    return DiscoveryFeed(items=items[:limit])
