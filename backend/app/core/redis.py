from __future__ import annotations

import asyncio
from typing import AsyncIterator

import redis.asyncio as aioredis

from app.core.config import settings

_pool: aioredis.Redis | None = None


async def get_redis() -> aioredis.Redis:
    global _pool
    if _pool is None:
        _pool = aioredis.from_url(settings.redis_url, encoding="utf-8", decode_responses=True)
    return _pool


async def rate_limit(key: str, limit: int, window: int) -> bool:
    redis = await get_redis()
    async with redis.pipeline(transaction=True) as pipe:
        while True:
            try:
                await pipe.watch(key)
                current = await redis.get(key)
                if current is None:
                    pipe.multi()
                    pipe.set(key, 1, ex=window)
                    await pipe.execute()
                    return True
                if int(current) >= limit:
                    await pipe.reset()
                    return False
                pipe.multi()
                pipe.incr(key)
                await pipe.execute()
                return True
            except aioredis.WatchError:
                await asyncio.sleep(0)
                continue


async def close_redis() -> None:
    global _pool
    if _pool:
        await _pool.close()
        _pool = None
