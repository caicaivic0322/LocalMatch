#!/usr/bin/env python
from __future__ import annotations

import asyncio

from sqlalchemy.dialects.postgresql import insert

from app.db.session import AsyncSessionLocal
from app.models.user import City, InterestTag

CITIES = [
    {"name": "Shanghai", "country_code": "CN", "latitude": 31.2304, "longitude": 121.4737},
    {"name": "Beijing", "country_code": "CN", "latitude": 39.9042, "longitude": 116.4074},
]

INTERESTS = [
    "美食探索", "户外徒步", "摄影", "桌游", "阅读", "手工DIY", "电影", "瑜伽", "旅行", "音乐会",
]


async def main() -> None:
    async with AsyncSessionLocal() as session:
        for payload in CITIES:
            stmt = insert(City).values(**payload).on_conflict_do_nothing(index_elements=['name'])
            await session.execute(stmt)
        for label in INTERESTS:
            stmt = insert(InterestTag).values(label=label, category='default').on_conflict_do_nothing(index_elements=['label'])
            await session.execute(stmt)
        await session.commit()


if __name__ == '__main__':
    asyncio.run(main())
