"""Construct webhook events the way a handler receives the request."""

import hashlib
import hmac
import json
import time
import typing

import httpx
import pytest

from magic_hour import webhooks

SECRET = "whsec_test"
BODY = json.dumps(
    {
        "type": "video.completed",
        "payload": {
            "id": "video-123",
            "name": None,
            "status": "complete",
            "type": "TEXT_TO_VIDEO",
            "created_at": "2024-01-01T00:00:00Z",
            "width": 512,
            "height": 960,
            "enabled": True,
            "start_seconds": 0,
            "end_seconds": 5,
            "total_frame_cost": 450,
            "credits_charged": 450,
            "fps": 30,
            "error": None,
            "downloads": [
                {
                    "url": "https://videos.magichour.ai/video-123/output.mp4",
                    "expires_at": "2024-01-02T00:00:00Z",
                }
            ],
            "download": {
                "url": "https://videos.magichour.ai/video-123/output.mp4",
                "expires_at": "2024-01-02T00:00:00Z",
            },
        },
    }
)


def signed_headers(timestamp: str, secret: str = SECRET) -> typing.Dict[str, str]:
    signature = hmac.new(
        secret.encode(), f"{timestamp}.{BODY}".encode(), hashlib.sha256
    ).hexdigest()
    return {
        "magic-hour-event-signature": signature,
        "magic-hour-event-timestamp": timestamp,
    }


def test_returns_the_typed_event_of_a_request_signed_with_the_webhook_secret() -> None:
    headers = signed_headers(str(int(time.time())))

    for payload in (BODY, BODY.encode()):
        event = webhooks.construct_event(payload, headers, secret=SECRET)

        assert event.type == "video.completed"
        assert event.payload.credits_charged == 450
        assert event.payload.downloads[0].expires_at == "2024-01-02T00:00:00Z"


def test_reads_the_signature_and_timestamp_from_any_kind_of_request_headers() -> None:
    headers = signed_headers(str(int(time.time())))
    mixed_case = {
        "Content-Type": "application/json",
        "Magic-Hour-Event-Signature": headers["magic-hour-event-signature"],
        "Magic-Hour-Event-Timestamp": headers["magic-hour-event-timestamp"],
    }

    for request_headers in (httpx.Headers(mixed_case), mixed_case):
        event = webhooks.construct_event(BODY, request_headers, secret=SECRET)
        assert event.type == "video.completed"


def test_reads_the_secret_from_the_environment_unless_one_is_passed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    headers = signed_headers(str(int(time.time())))

    monkeypatch.setenv("MAGIC_HOUR_WEBHOOK_SECRET", SECRET)
    assert webhooks.construct_event(BODY, headers).type == "video.completed"

    monkeypatch.setenv("MAGIC_HOUR_WEBHOOK_SECRET", "other")
    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, headers)
    event = webhooks.construct_event(BODY, headers, secret=SECRET)
    assert event.type == "video.completed"


def test_raises_when_there_is_no_webhook_secret(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    unsigned = signed_headers(str(int(time.time())), secret="")

    monkeypatch.delenv("MAGIC_HOUR_WEBHOOK_SECRET", raising=False)
    with pytest.raises(ValueError, match="Missing the webhook secret"):
        webhooks.construct_event(BODY, unsigned)
    monkeypatch.setenv("MAGIC_HOUR_WEBHOOK_SECRET", "")
    with pytest.raises(ValueError, match="Missing the webhook secret"):
        webhooks.construct_event(BODY, unsigned)
    with pytest.raises(ValueError, match="Missing the webhook secret"):
        webhooks.construct_event(BODY, unsigned, secret="")


def test_raises_for_a_request_that_does_not_match_the_signature() -> None:
    timestamp = str(int(time.time()))
    headers = signed_headers(timestamp)

    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY + " ", headers, secret=SECRET)
    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, headers, secret="other")
    with pytest.raises(
        webhooks.WebhookVerificationError, match="Missing the magic-hour-event"
    ):
        webhooks.construct_event(
            BODY, {"magic-hour-event-timestamp": timestamp}, secret=SECRET
        )


def test_raises_for_a_timestamp_outside_the_tolerance() -> None:
    stale = signed_headers(str(int(time.time()) - 301))

    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, stale, secret=SECRET)
    event = webhooks.construct_event(BODY, stale, secret=SECRET, tolerance=600)
    assert event.type == "video.completed"
