from __future__ import annotations

import json
import uuid

from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user
from app.db.session import get_session
from app.services.messaging import append_message, ensure_conversation

router = APIRouter()


@router.websocket("/ws/chat/{conversation_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    conversation_id: uuid.UUID,
    session: AsyncSession = Depends(get_session),
):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            message = await append_message(
                session,
                conversation_id=conversation_id,
                sender_id=uuid.UUID(payload["sender_user_id"]),
                message_type=payload["type"],
                body_text=payload.get("body_text"),
                media_object=payload.get("media_object"),
            )
            await session.commit()
            await websocket.send_json(
                {
                    "id": message.id,
                    "type": message.type,
                    "body_text": message.body_text,
                    "media_object": message.media_object,
                    "sender_user_id": str(message.sender_user_id),
                    "delivery_status": message.delivery_status,
                    "created_at": message.created_at.isoformat(),
                }
            )
    except WebSocketDisconnect:
        await websocket.close()
