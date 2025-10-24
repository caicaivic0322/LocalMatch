from __future__ import annotations

import logging

logger = logging.getLogger(__name__)


def notify_reporter(reporter_id: str, message: str) -> None:
    logger.info("notify_reporter", extra={"reporter": reporter_id, "message": message})


def notify_match(match_id: int, payload: dict[str, str]) -> None:
    logger.info("notify_match", extra={"match_id": match_id, **payload})
