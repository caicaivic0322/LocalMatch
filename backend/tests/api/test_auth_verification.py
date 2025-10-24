import pytest
from httpx import AsyncClient
from fastapi import HTTPException

from app.main import app


@pytest.mark.asyncio
async def test_request_code(monkeypatch):
    async def fake_request_code(*args, **kwargs):
        return None

    monkeypatch.setattr('app.api.routes.auth.auth_service.request_code', fake_request_code)

    async with AsyncClient(app=app, base_url='http://test') as client:
        response = await client.post('/api/v1/auth/request-code', json={'destination': '+8613566668888', 'channel': 'sms'})
        assert response.status_code == 202


@pytest.mark.asyncio
async def test_verify_code_missing(monkeypatch):
    async def fake_verify(*args, **kwargs):
        raise HTTPException(status_code=400, detail='Verification pending')

    monkeypatch.setattr('app.api.routes.auth.auth_service.verify_code', fake_verify)

    async with AsyncClient(app=app, base_url='http://test') as client:
        response = await client.post('/api/v1/auth/verify-code', json={'destination': 'foo@example.com', 'channel': 'email', 'code': '000000'})
        assert response.status_code == 400
        assert response.json()['detail'] == 'Verification pending'
