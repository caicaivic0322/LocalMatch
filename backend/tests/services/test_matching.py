import pytest

from app.services import interaction


@pytest.mark.asyncio
async def test_like_without_match(monkeypatch):
    class DummySession:
        def __init__(self):
            self.actions = []

        def add(self, obj):
            self.actions.append(obj)

        async def flush(self):
            pass

        async def scalar(self, stmt):
            return None

        async def commit(self):
            pass

    session = DummySession()
    result = await interaction.record_interaction(session, actor_id=1, target_id=2, action="skip")
    assert result is None
