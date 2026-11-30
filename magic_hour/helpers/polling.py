import math
import time
import typing


def validate_max_wait_seconds(max_wait_seconds: typing.Optional[float]) -> None:
    if max_wait_seconds is None:
        return
    if isinstance(max_wait_seconds, bool) or not isinstance(
        max_wait_seconds, (int, float)
    ):
        raise TypeError(
            f"max_wait_seconds must be a number or None, got {type(max_wait_seconds).__name__}"
        )
    if not math.isfinite(max_wait_seconds) or max_wait_seconds <= 0:
        raise ValueError(
            f"max_wait_seconds must be a finite number greater than 0, got {max_wait_seconds}"
        )


def polling_deadline(
    max_wait_seconds: typing.Optional[float],
) -> typing.Optional[float]:
    if max_wait_seconds is None:
        return None
    return time.monotonic() + max_wait_seconds


def remaining_seconds(deadline: float) -> float:
    return deadline - time.monotonic()
