"""
apps/core/retry.py

Small retry helpers for database deadlocks / serialization conflicts.

Used by sequences, promotion, and other write-heavy services.
"""

from __future__ import annotations

import functools
import logging
import random
import time
from typing import Callable, TypeVar, ParamSpec, Optional

from django.db import DatabaseError, OperationalError, transaction

logger = logging.getLogger(__name__)

P = ParamSpec("P")
R = TypeVar("R")


DEADLOCK_MARKERS = (
    "deadlock detected",
    "could not serialize access",
    "serialization failure",
    "lock timeout",
    "database is locked",
)


def _is_retryable_db_error(exc: BaseException) -> bool:
    message = str(exc).lower()
    return any(marker in message for marker in DEADLOCK_MARKERS)


def retry_on_deadlock(
    max_retries: int = 3,
    base_delay: float = 0.15,
    max_delay: float = 2.0,
    backoff_base: Optional[float] = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """
    Retry a function when the database reports a deadlock/serialization failure.

    Usage:
        @retry_on_deadlock()
        def next_number(...):
            ...
    """
    if backoff_base is not None:
        base_delay = backoff_base

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            last_exc: BaseException | None = None

            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except (OperationalError, DatabaseError) as exc:
                    last_exc = exc
                    if attempt >= max_retries or not _is_retryable_db_error(exc):
                        raise

                    delay = min(max_delay, base_delay * (2 ** attempt))
                    delay += random.uniform(0, delay / 2)
                    logger.warning(
                        "Retryable DB error in %s, attempt %s/%s, retrying in %.2fs: %s",
                        func.__name__,
                        attempt + 1,
                        max_retries,
                        delay,
                        str(exc)[:300],
                    )
                    # Ensure the broken transaction is closed before retry.
                    transaction.set_rollback(False)
                    time.sleep(delay)

            assert last_exc is not None
            raise last_exc

        return wrapper

    return decorator
