import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_ws_connects_and_closes():
    with client.websocket_connect("/ws/chat/123e4567-e89b-12d3-a456-426614174000") as websocket:
        websocket.close()
