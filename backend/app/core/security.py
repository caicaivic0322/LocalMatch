from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any, Dict

import jwt
from fastapi import HTTPException, status

from app.core.config import settings


class JWTSigner:
    def __init__(self) -> None:
        self._private_key = Path(settings.jwt_private_key_path).read_text()
        self._public_key = Path(settings.jwt_public_key_path).read_text()

    def encode(self, subject: str, minutes: int, scopes: list[str] | None = None) -> str:
        now = dt.datetime.utcnow()
        payload: Dict[str, Any] = {
            "sub": subject,
            "iat": now,
            "exp": now + dt.timedelta(minutes=minutes),
            "scopes": scopes or [],
        }
        return jwt.encode(payload, self._private_key, algorithm="RS256")

    def decode(self, token: str) -> Dict[str, Any]:
        try:
            return jwt.decode(token, self._public_key, algorithms=["RS256"])
        except jwt.PyJWTError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc


signer = JWTSigner()
