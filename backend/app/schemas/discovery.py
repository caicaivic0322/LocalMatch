from __future__ import annotations

import uuid

from pydantic import BaseModel


class DiscoveryCard(BaseModel):
    user_id: uuid.UUID
    display_name: str
    city: str
    match_score: float
    interests: list[str]
    avatar_url: str | None


class DiscoveryFeed(BaseModel):
    items: list[DiscoveryCard]
    next_cursor: str | None = None
