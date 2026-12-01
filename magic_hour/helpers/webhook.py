import hashlib
import hmac
import os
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


class WebhookVerificationError(Exception):
    """
    A webhook request that was not signed with the webhook secret, or whose
    timestamp is outside the tolerance.
    """


class WebhookHeaders(typing_extensions.Protocol):
    """
    The headers of a webhook request: `request.headers` in FastAPI, Flask or
    Django, or a plain `dict`.
    """

    def get(self, key: str, /) -> typing.Optional[str]: ...


def _read_header(headers: WebhookHeaders, name: str) -> typing.Optional[str]:
    value = headers.get(name)
    if value is None and isinstance(headers, typing.Mapping):
        for key, candidate in headers.items():
            if isinstance(key, str) and key.lower() == name:
                return str(candidate)
    return value


def construct_event(
    payload: typing.Union[str, bytes],
    headers: WebhookHeaders,
    *,
    secret: typing.Optional[str] = None,
    tolerance: float = 300,
) -> WebhookEvent:
    """
    Verify a webhook request and return its typed event. The payload is the
    same model that the matching `video_projects.get`, `image_projects.get` or
    `audio_projects.get` returns.

    Pass the raw request body, before any JSON parsing, and the request
    headers. The signature and timestamp are read from the
    `magic-hour-event-signature` and `magic-hour-event-timestamp` headers.
    The webhook secret is read from the `MAGIC_HOUR_WEBHOOK_SECRET` environment
    variable unless `secret` is set.

    Raises `WebhookVerificationError` if the signature does not match or the
    timestamp is more than `tolerance` seconds from now. Raises `ValueError`
    if there is no webhook secret, and `pydantic.ValidationError` if the body
    is not a `video.*`, `image.*` or `audio.*` event known to this SDK version.
    """
    if secret is None:
        secret = os.getenv("MAGIC_HOUR_WEBHOOK_SECRET")
    if not secret:
        raise ValueError(
            "Missing the webhook secret. Set MAGIC_HOUR_WEBHOOK_SECRET or pass `secret`."
        )
    signature = _read_header(headers, "magic-hour-event-signature")
    timestamp = _read_header(headers, "magic-hour-event-timestamp")
    if not signature or not timestamp:
        raise WebhookVerificationError(
            "Missing the magic-hour-event-signature or magic-hour-event-timestamp header."
        )

    raw_payload = payload.encode() if isinstance(payload, str) else payload
    expected = hmac.new(
        secret.encode(), timestamp.encode() + b"." + raw_payload, hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        raise WebhookVerificationError("The signature does not match the payload.")

    try:
        age = abs(time.time() - float(timestamp))
    except ValueError:
        age = float("inf")
    if not age <= tolerance:
        raise WebhookVerificationError("The timestamp is outside the tolerance.")

    return _webhook_event.validate_json(raw_payload)
