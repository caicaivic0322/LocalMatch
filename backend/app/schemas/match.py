from __future__ import annotations

import datetime as dt
import uuid

from pydantic import BaseModel


class LikeRequest(BaseModel):
    target_user_id: uuid.UUID
    action: str  # like | skip


class MatchSummary(BaseModel):
    match_id: int
    user_id: uuid.UUID
    display_name: str
    last_message_preview: str | None = None
    updated_at: dt.datetime


class MessagePayload(BaseModel):
    type: str
    body_text: str | None = None
    media_object: str | None = None


class MessageResponse(MessagePayload):
    id: int
    sender_user_id: uuid.UUID
    delivery_status: str
    created_at: dt.datetime
