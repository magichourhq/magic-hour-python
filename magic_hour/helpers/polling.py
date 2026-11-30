import math
import time
import typing


class VideoProjectPollingTimeoutError(Exception):
    """
    Raised when `max_wait_seconds` runs out before a video project reaches a
    terminal status (`complete`, `error` or `canceled`).

    The polling budget only bounds how long the SDK keeps checking. The project
    keeps running on the server, is not canceled, and has not failed. Resume by
    calling `check_result(id=error.project_id, ...)` again. Do not start a new
    generation because of this error.
    """

    def __init__(
        self,
        *,
        project_id: str,
        status: str,
        max_wait_seconds: float,
        last_response: typing.Any,
    ) -> None:
        self.project_id = project_id
        self.status = status
        self.max_wait_seconds = max_wait_seconds
        self.last_response = last_response
        super().__init__(
            f"Video project {project_id} still has status '{status}' after polling "
            f"for {max_wait_seconds} seconds. The project is still running on the "
            "server and was not canceled. Resume with "
            f"client.v1.video_projects.check_result(id='{project_id}', ...)."
        )


def validate_max_wait_seconds(max_wait_seconds: typing.Optional[float]) -> None:
    """Reject anything other than None or a finite number greater than zero."""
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
    """Return a `time.monotonic()` deadline, or None when polling is unbounded."""
    if max_wait_seconds is None:
        return None
    return time.monotonic() + max_wait_seconds


def remaining_seconds(deadline: float) -> float:
    return deadline - time.monotonic()
