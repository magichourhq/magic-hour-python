"""Construct webhook events the way a handler receives the request."""

import hashlib
import hmac
import json
import time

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


def sign(timestamp: str) -> str:
    return hmac.new(
        SECRET.encode(), f"{timestamp}.{BODY}".encode(), hashlib.sha256
    ).hexdigest()


def test_returns_the_typed_event_of_a_request_signed_with_the_webhook_secret() -> None:
    timestamp = str(int(time.time()))
    signature = sign(timestamp)

    for payload in (BODY, BODY.encode()):
        event = webhooks.construct_event(payload, signature, timestamp, secret=SECRET)

        assert event.type == "video.completed"
        assert event.payload.credits_charged == 450
        assert event.payload.downloads[0].expires_at == "2024-01-02T00:00:00Z"


def test_reads_the_secret_from_the_environment_unless_one_is_passed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    timestamp = str(int(time.time()))
    signature = sign(timestamp)

    monkeypatch.setenv("MAGIC_HOUR_WEBHOOK_SECRET", SECRET)
    assert webhooks.construct_event(BODY, signature, timestamp).type == (
        "video.completed"
    )

    monkeypatch.setenv("MAGIC_HOUR_WEBHOOK_SECRET", "other")
    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, signature, timestamp)
    event = webhooks.construct_event(BODY, signature, timestamp, secret=SECRET)
    assert event.type == "video.completed"


def test_raises_when_there_is_no_webhook_secret(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    timestamp = str(int(time.time()))
    unsigned = hmac.new(b"", f"{timestamp}.{BODY}".encode(), hashlib.sha256).hexdigest()

    monkeypatch.delenv("MAGIC_HOUR_WEBHOOK_SECRET", raising=False)
    with pytest.raises(ValueError, match="Missing the webhook secret"):
        webhooks.construct_event(BODY, unsigned, timestamp)
    monkeypatch.setenv("MAGIC_HOUR_WEBHOOK_SECRET", "")
    with pytest.raises(ValueError, match="Missing the webhook secret"):
        webhooks.construct_event(BODY, unsigned, timestamp)
    with pytest.raises(ValueError, match="Missing the webhook secret"):
        webhooks.construct_event(BODY, unsigned, timestamp, secret="")


def test_raises_for_a_request_that_does_not_match_the_signature() -> None:
    timestamp = str(int(time.time()))
    signature = sign(timestamp)

    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY + " ", signature, timestamp, secret=SECRET)
    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, signature, timestamp, secret="other")
    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, None, timestamp, secret=SECRET)


def test_raises_for_a_timestamp_outside_the_tolerance() -> None:
    stale = str(int(time.time()) - 301)

    with pytest.raises(webhooks.WebhookVerificationError):
        webhooks.construct_event(BODY, sign(stale), stale, secret=SECRET)
    event = webhooks.construct_event(
        BODY, sign(stale), stale, secret=SECRET, tolerance=600
    )
    assert event.type == "video.completed"
