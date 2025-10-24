import secrets
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends

from app.api.dependencies.auth import get_current_user

router = APIRouter()


@router.post("/media/upload-url")
async def upload_url(current_user=Depends(get_current_user)) -> dict[str, str]:
    key = f"uploads/{current_user.id}/{secrets.token_hex(8)}"
    # Placeholder presigned url (would call MinIO)
    expires = datetime.utcnow() + timedelta(minutes=5)
    url = f"http://minio:9000/media/{key}?signature={secrets.token_hex(16)}&expires={int(expires.timestamp())}"
    return {"upload_url": url, "object_key": key}
