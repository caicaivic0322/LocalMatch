import asyncio

import pytest

from app.schemas.discovery import DiscoveryFeed


@pytest.mark.asyncio
async def test_discovery_feed_empty(monkeypatch):
    from app.services import discovery

    class DummySession:
        async def get(self, model, user_id):
            return None

    feed = await discovery.load_feed(DummySession(), user_id=1)
    assert isinstance(feed, DiscoveryFeed)
    assert feed.items == []
