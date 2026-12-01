"""Verify and parse webhook requests the way a handler receives them."""

import hashlib
import hmac
import json
import time

from magic_hour import parse_webhook_event, verify_webhook_signature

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


def test_accepts_a_request_signed_with_the_webhook_secret() -> None:
    timestamp = str(int(time.time()))
    signature = sign(timestamp)

    for body in (BODY, BODY.encode()):
        assert verify_webhook_signature(
            body=body, signature=signature, timestamp=timestamp, secret=SECRET
        )


def test_rejects_a_request_that_does_not_match_the_signature() -> None:
    timestamp = str(int(time.time()))
    signature = sign(timestamp)

    assert not verify_webhook_signature(
        body=BODY + " ", signature=signature, timestamp=timestamp, secret=SECRET
    )
    assert not verify_webhook_signature(
        body=BODY, signature=signature, timestamp=timestamp, secret="other"
    )
    assert not verify_webhook_signature(
        body=BODY, signature=None, timestamp=timestamp, secret=SECRET
    )


def test_rejects_a_timestamp_outside_the_tolerance() -> None:
    stale = str(int(time.time()) - 301)

    assert not verify_webhook_signature(
        body=BODY, signature=sign(stale), timestamp=stale, secret=SECRET
    )


def test_parses_the_event_with_a_typed_payload() -> None:
    event = parse_webhook_event(BODY)

    assert event.type == "video.completed"
    assert event.payload.credits_charged == 450
    assert event.payload.downloads[0].expires_at == "2024-01-02T00:00:00Z"
