from __future__ import annotations

import datetime as dt
import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.match import Conversation, Match, Message, MessageDelivery, MessageType


async def ensure_conversation(session: AsyncSession, match_id: int) -> Conversation:
    convo = await session.scalar(select(Conversation).where(Conversation.match_id == match_id))
    if convo:
        return convo
    convo = Conversation(match_id=match_id)
    session.add(convo)
    await session.flush()
    return convo


async def append_message(
    session: AsyncSession,
    conversation_id: uuid.UUID,
    sender_id: uuid.UUID,
    message_type: str,
    body_text: str | None = None,
    media_object: str | None = None,
) -> Message:
    if message_type == MessageType.text and not body_text:
        raise ValueError("Text messages require body")
    if message_type == MessageType.image and not media_object:
        raise ValueError("Image messages require object key")

    message = Message(
        conversation_id=conversation_id,
        sender_user_id=sender_id,
        type=message_type,
        body_text=body_text,
        media_object=media_object,
        delivery_status=MessageDelivery.pending,
    )
    session.add(message)
    await session.flush()
    return message
