import asyncio
import time
from typing import Awaitable, Callable, Iterator, TypeVar

import httpx

from magic_hour.core import ApiError
from magic_hour.helpers.logger import get_sdk_logger

logger = get_sdk_logger(__name__)

T = TypeVar("T")

# About seven seconds in total, then the error is raised as usual
_RETRY_DELAYS = (1.0, 2.0, 4.0)


def _is_temporary(error: Exception) -> bool:
    if isinstance(error, ApiError):
        return error.status_code in (429, 500, 502, 503, 504)
    return isinstance(error, httpx.TransportError) and not isinstance(
        error, (httpx.UnsupportedProtocol, httpx.LocalProtocolError)
    )


def _next_delay(error: Exception, delays: Iterator[float], deadline: float) -> float:
    """Seconds to wait before trying again. Raises the error when it should not be retried."""
    delay = next(delays, None)
    remaining = deadline - time.monotonic()
    if delay is None or delay >= remaining or not _is_temporary(error):
        raise error
    logger.warning("Request failed, trying again in %s seconds", delay)
    return delay


def retry_sync(read: Callable[[], T], deadline: float = float("inf")) -> T:
    """
    Run a read that is safe to repeat, trying again when the connection drops or the
    server is briefly unavailable. Never use it for a request that creates something.
    """
    delays = iter(_RETRY_DELAYS)
    while True:
        try:
            return read()
        except Exception as error:
            delay = _next_delay(error, delays, deadline)
            time.sleep(delay)
            if time.monotonic() >= deadline:
                raise


async def retry_async(
    read: Callable[[], Awaitable[T]], deadline: float = float("inf")
) -> T:
    """Async version of `retry_sync`."""
    delays = iter(_RETRY_DELAYS)
    while True:
        try:
            return await read()
        except Exception as error:
            delay = _next_delay(error, delays, deadline)
            await asyncio.sleep(delay)
            if time.monotonic() >= deadline:
                raise
