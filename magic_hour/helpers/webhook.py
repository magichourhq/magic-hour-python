import hashlib
import hmac
import json
import time
import typing

import pydantic
import typing_extensions

from magic_hour.types import models


class VideoWebhookEvent(pydantic.BaseModel):
    type: typing_extensions.Literal["video.started", "video.completed", "video.errored"]
    payload: models.V1VideoProjectsGetResponse


class ImageWebhookEvent(pydantic.BaseModel):
    type: typing_extensions.Literal["image.started", "image.completed", "image.errored"]
    payload: models.V1ImageProjectsGetResponse


class AudioWebhookEvent(pydantic.BaseModel):
    type: typing_extensions.Literal["audio.started", "audio.completed", "audio.errored"]
    payload: models.V1AudioProjectsGetResponse


WebhookEvent = typing.Union[VideoWebhookEvent, ImageWebhookEvent, AudioWebhookEvent]

_webhook_event: pydantic.TypeAdapter[WebhookEvent] = pydantic.TypeAdapter(WebhookEvent)


def verify_webhook_signature(
    *,
    body: typing.Union[str, bytes],
    signature: typing.Optional[str],
    timestamp: typing.Optional[str],
    secret: str,
    tolerance_seconds: float = 300,
) -> bool:
    """
    Check that a webhook request was sent by Magic Hour.

    Pass the raw request body, before any JSON parsing, and the
    `magic-hour-event-signature` and `magic-hour-event-timestamp` headers.
    """
    if not signature or not timestamp:
        return False

    raw_body = body.encode() if isinstance(body, str) else body
    expected = hmac.new(
        secret.encode(), timestamp.encode() + b"." + raw_body, hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        return False

    return abs(time.time() - int(timestamp)) <= tolerance_seconds


def parse_webhook_event(body: typing.Union[str, bytes]) -> WebhookEvent:
    """
    Parse the raw body of a webhook request into a typed event. The payload is
    the same model that the matching `video_projects.get`, `image_projects.get`
    or `audio_projects.get` returns.

    Verify the request with `verify_webhook_signature` first.
    """
    event = json.loads(body)
    # The webhook reference leaves out these two deprecated project fields.
    event["payload"] = {"download": None, "total_frame_cost": 0, **event["payload"]}
    return _webhook_event.validate_python(event)
