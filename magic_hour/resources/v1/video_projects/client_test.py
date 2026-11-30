import asyncio
import datetime
import pytest
import httpx
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable, Generator, Literal, Union, List
from unittest.mock import Mock, AsyncMock, patch

from magic_hour import VideoProjectPollingTimeoutError
from magic_hour.types import models
from magic_hour.resources.v1.text_to_video.client import (
    TextToVideoClient,
    AsyncTextToVideoClient,
)
from magic_hour.resources.v1.video_projects.client import (
    VideoProjectsClient,
    AsyncVideoProjectsClient,
)


class DummyResponse(models.V1VideoProjectsGetResponse):
    """Helper response with defaults"""

    def __init__(
        self,
        *,
        status: Literal[
            "complete", "queued", "rendering", "error", "canceled"
        ] = "complete",
        download_url: Union[str, None] = None,
        error: Union[str, None] = None,
    ):
        # Create error object if error string is provided
        error_obj = None
        if error:
            error_obj = models.V1VideoProjectsGetResponseError(
                code="TEST_ERROR", message=error
            )

        super().__init__(
            id="test-id",
            created_at=datetime.datetime.now().isoformat(),
            credits_charged=0,
            download=None,
            downloads=(
                [
                    models.V1VideoProjectsGetResponseDownloadsItem(
                        url=download_url, expires_at="2024-01-01T00:00:00Z"
                    )
                ]
                if download_url
                else []
            ),
            enabled=True,
            end_seconds=10.0,
            error=error_obj,
            fps=30.0,
            height=1080,
            name="test-name",
            start_seconds=0.0,
            status=status,
            total_frame_cost=0,
            type="test-type",
            width=1920,
        )


@pytest.fixture
def mock_base_client() -> Generator[Mock, None, None]:
    yield Mock()


@pytest.fixture
def mock_async_base_client() -> Generator[AsyncMock, None, None]:
    yield AsyncMock()


def test_delete_calls_base_client(mock_base_client: Mock) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)
    client.delete(id="123")

    mock_base_client.request.assert_called_once()
    call = mock_base_client.request.call_args[1]
    assert call["method"] == "DELETE"
    assert "/v1/video-projects/123" in call["path"]


def test_get_calls_base_client(mock_base_client: Mock) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)
    mock_base_client.request.return_value = DummyResponse()

    resp = client.get(id="abc")

    mock_base_client.request.assert_called_once()
    assert isinstance(resp, models.V1VideoProjectsGetResponse)
    assert resp.id == "test-id"


def test_check_result_no_wait_no_download(mock_base_client: Mock) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)
    mock_base_client.request.return_value = DummyResponse(status="queued")

    resp = client.check_result(
        id="xyz",
        wait_for_completion=False,
        download_outputs=False,
    )

    assert resp.downloaded_paths is None


def test_check_result_wait_until_complete(
    monkeypatch: Any, mock_base_client: Mock
) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)

    # First calls return queued, then complete
    mock_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    monkeypatch.setattr("time.sleep", lambda _: None)  # type: ignore

    resp = client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    assert resp.downloaded_paths is None


def test_check_result_download_outputs(
    tmp_path: Path, mock_base_client: Mock, monkeypatch: Any
) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)

    file_url = "https://example.com/file.mp4"
    mock_base_client.request.return_value = DummyResponse(
        status="complete",
        download_url=file_url,
    )

    # Create a mock response for httpx
    mock_request = httpx.Request("GET", "https://example.com/file.mp4")
    mock_response = httpx.Response(200, content=b"fake mp4", request=mock_request)

    # Mock the httpx.Client class
    class MockClient:
        def __init__(self):
            pass

        def __enter__(self) -> "MockClient":
            return self

        def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
            pass

        def get(self, url: str) -> httpx.Response:
            return mock_response

    monkeypatch.setattr(httpx, "Client", MockClient)

    resp = client.check_result(
        id="xyz",
        wait_for_completion=True,
        download_outputs=True,
        download_directory=str(tmp_path),
    )

    assert resp.status == "complete"
    assert resp.downloaded_paths
    saved_file = Path(resp.downloaded_paths[0])
    assert saved_file.exists()
    assert saved_file.read_bytes() == b"fake mp4"


def test_check_result_error_status(mock_base_client: Mock) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)
    mock_base_client.request.return_value = DummyResponse(status="error", error="Boom!")

    resp = client.check_result(
        id="err", wait_for_completion=True, download_outputs=False
    )
    assert resp.status == "error"
    assert resp.error is not None
    assert resp.error.message == "Boom!"
    assert resp.downloaded_paths is None


def test_check_result_canceled_status(mock_base_client: Mock) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)
    mock_base_client.request.return_value = DummyResponse(status="canceled")

    resp = client.check_result(
        id="cancel", wait_for_completion=True, download_outputs=False
    )
    assert resp.status == "canceled"
    assert resp.downloaded_paths is None


def test_check_result_poll_interval_default(
    mock_base_client: Mock, monkeypatch: Any
) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)

    # First calls return queued, then complete
    mock_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    # Mock time.sleep to track calls
    sleep_calls: List[float] = []

    def mock_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatch.setattr("time.sleep", mock_sleep)

    resp = client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    # Should have slept once with default interval (0.5)
    assert len(sleep_calls) == 1
    assert sleep_calls[0] == 0.5


def test_check_result_poll_interval_custom(
    mock_base_client: Mock, monkeypatch: Any
) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)

    # Set custom poll interval
    monkeypatch.setenv("MAGIC_HOUR_POLL_INTERVAL", "1.0")

    # First calls return queued, then complete
    mock_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    # Mock time.sleep to track calls
    sleep_calls: List[float] = []

    def mock_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatch.setattr("time.sleep", mock_sleep)

    resp = client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    # Should have slept once with custom interval (1.0)
    assert len(sleep_calls) == 1
    assert sleep_calls[0] == 1.0


def test_check_result_poll_interval_multiple_polls(
    mock_base_client: Mock, monkeypatch: Any
) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)

    # Set custom poll interval
    monkeypatch.setenv("MAGIC_HOUR_POLL_INTERVAL", "0.1")

    # Multiple calls return queued before complete
    mock_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="queued"),
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    # Mock time.sleep to track calls
    sleep_calls: List[float] = []

    def mock_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatch.setattr("time.sleep", mock_sleep)

    resp = client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    # Should have slept 3 times with custom interval (0.1)
    assert len(sleep_calls) == 3
    assert all(sleep_time == 0.1 for sleep_time in sleep_calls)


@pytest.mark.asyncio
async def test_async_delete_calls_base_client(
    mock_async_base_client: AsyncMock,
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)
    await client.delete(id="456")

    mock_async_base_client.request.assert_called_once()
    call = mock_async_base_client.request.call_args[1]
    assert call["method"] == "DELETE"
    assert "/v1/video-projects/456" in call["path"]


@pytest.mark.asyncio
async def test_async_get_calls_base_client(mock_async_base_client: AsyncMock) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)
    mock_async_base_client.request.return_value = DummyResponse()

    resp = await client.get(id="zzz")

    mock_async_base_client.request.assert_called_once()
    assert isinstance(resp, models.V1VideoProjectsGetResponse)
    assert resp.id == "test-id"


@pytest.mark.asyncio
async def test_async_check_result_no_wait_no_download(
    mock_async_base_client: AsyncMock,
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)
    mock_async_base_client.request.return_value = DummyResponse(status="queued")

    resp = await client.check_result(
        id="xyz",
        wait_for_completion=False,
        download_outputs=False,
    )

    assert resp.downloaded_paths is None


@pytest.mark.asyncio
async def test_async_check_result_wait_until_complete_yields_to_other_tasks(
    mock_async_base_client: AsyncMock, monkeypatch: Any
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    # First calls return queued, then complete
    mock_async_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    monkeypatch.setenv("MAGIC_HOUR_POLL_INTERVAL", "0")
    heartbeat = asyncio.Event()
    asyncio.get_running_loop().call_soon(heartbeat.set)

    resp = await client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert heartbeat.is_set(), "Polling blocked other event-loop tasks"
    assert resp.status == "complete"
    assert resp.downloaded_paths is None


@pytest.mark.asyncio
async def test_async_check_result_download_outputs(
    tmp_path: Path, mock_async_base_client: AsyncMock, monkeypatch: Any
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    file_url = "https://example.com/file.mp4"
    mock_async_base_client.request.return_value = DummyResponse(
        status="complete",
        download_url=file_url,
    )

    # Create a mock response for httpx
    mock_request = httpx.Request("GET", "https://example.com/file.mp4")
    mock_response = httpx.Response(200, content=b"fake mp4", request=mock_request)

    # Mock the httpx.AsyncClient class
    class MockAsyncClient:
        def __init__(self):
            pass

        async def __aenter__(self) -> "MockAsyncClient":
            return self

        async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
            pass

        async def get(self, url: str) -> httpx.Response:
            return mock_response

    monkeypatch.setattr(httpx, "AsyncClient", MockAsyncClient)

    resp = await client.check_result(
        id="xyz",
        wait_for_completion=True,
        download_outputs=True,
        download_directory=str(tmp_path),
    )

    assert resp.status == "complete"
    assert resp.downloaded_paths
    saved_file = Path(resp.downloaded_paths[0])
    assert saved_file.exists()
    assert saved_file.read_bytes() == b"fake mp4"


@pytest.mark.asyncio
async def test_async_check_result_error_status(
    mock_async_base_client: AsyncMock,
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)
    mock_async_base_client.request.return_value = DummyResponse(
        status="error", error="Boom!"
    )

    resp = await client.check_result(
        id="err", wait_for_completion=True, download_outputs=False
    )
    assert resp.status == "error"
    assert resp.error is not None
    assert resp.error.message == "Boom!"
    assert resp.downloaded_paths is None


@pytest.mark.asyncio
async def test_async_check_result_canceled_status(
    mock_async_base_client: AsyncMock,
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)
    mock_async_base_client.request.return_value = DummyResponse(status="canceled")

    resp = await client.check_result(
        id="cancel", wait_for_completion=True, download_outputs=False
    )
    assert resp.status == "canceled"
    assert resp.downloaded_paths is None


@pytest.mark.asyncio
async def test_async_check_result_poll_interval_default(
    mock_async_base_client: AsyncMock, monkeypatch: Any
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    # First calls return queued, then complete
    mock_async_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    # Track awaited polling intervals
    sleep_calls: List[float] = []

    async def mock_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatch.setattr("asyncio.sleep", mock_sleep)

    resp = await client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    # Should have slept once with default interval (0.5)
    assert len(sleep_calls) == 1
    assert sleep_calls[0] == 0.5


@pytest.mark.asyncio
async def test_async_check_result_poll_interval_custom(
    mock_async_base_client: AsyncMock, monkeypatch: Any
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    # Set custom poll interval
    monkeypatch.setenv("MAGIC_HOUR_POLL_INTERVAL", "2.0")

    # First calls return queued, then complete
    mock_async_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    # Track awaited polling intervals
    sleep_calls: List[float] = []

    async def mock_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatch.setattr("asyncio.sleep", mock_sleep)

    resp = await client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    # Should have slept once with custom interval (2.0)
    assert len(sleep_calls) == 1
    assert sleep_calls[0] == 2.0


@pytest.mark.asyncio
async def test_async_check_result_poll_interval_multiple_polls(
    mock_async_base_client: AsyncMock, monkeypatch: Any
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    # Set custom poll interval
    monkeypatch.setenv("MAGIC_HOUR_POLL_INTERVAL", "0.3")

    # Multiple calls return queued before complete
    mock_async_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="queued"),
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]

    # Track awaited polling intervals
    sleep_calls: List[float] = []

    async def mock_sleep(seconds: float) -> None:
        sleep_calls.append(seconds)

    monkeypatch.setattr("asyncio.sleep", mock_sleep)

    resp = await client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"
    # Should have slept 3 times with custom interval (0.3)
    assert len(sleep_calls) == 3
    assert all(sleep_time == 0.3 for sleep_time in sleep_calls)


class FakeClock:
    """Controlled monotonic clock. Sleeping and requests advance it."""

    def __init__(self, request_latency: float = 0.0) -> None:
        self.now = 0.0
        self.request_latency = request_latency
        self.sleeps: List[float] = []

    def monotonic(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        self.now += seconds

    async def async_sleep(self, seconds: float) -> None:
        self.sleep(seconds)


def _install_clock(monkeypatch: Any, clock: FakeClock) -> None:
    monkeypatch.setenv("MAGIC_HOUR_POLL_INTERVAL", "0.5")
    # Patch only the polling helper's clock. Replacing time.monotonic globally
    # would also change the asyncio event loop's clock.
    monkeypatch.setattr(
        "magic_hour.helpers.polling.time",
        SimpleNamespace(monotonic=clock.monotonic),
    )
    monkeypatch.setattr("time.sleep", clock.sleep)
    monkeypatch.setattr("asyncio.sleep", clock.async_sleep)


def _requests(clock: FakeClock, statuses: List[Any]) -> Callable[..., DummyResponse]:
    """Mock side effect that advances the clock by the request latency."""
    responses = iter([DummyResponse(status=s) for s in statuses])

    def side_effect(*_args: Any, **_kwargs: Any) -> DummyResponse:
        clock.now += clock.request_latency
        return next(responses)

    return side_effect


def test_check_result_max_wait_stops_polling_and_reports_project(
    monkeypatch: Any, mock_base_client: Mock
) -> None:
    clock = FakeClock()
    _install_clock(monkeypatch, clock)
    mock_base_client.request.side_effect = _requests(
        clock, ["queued"] + ["rendering"] * 10
    )
    client = VideoProjectsClient(base_client=mock_base_client)

    with pytest.raises(VideoProjectPollingTimeoutError) as exc_info:
        client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=True,
            max_wait_seconds=1.2,
        )

    err = exc_info.value
    assert err.project_id == "xyz"
    assert err.status == "rendering"
    assert err.max_wait_seconds == 1.2
    assert err.last_response.status == "rendering"
    assert "still running" in str(err)
    # Initial check plus three polls; the last sleep is capped to the budget left.
    assert mock_base_client.request.call_count == 4
    assert clock.sleeps == pytest.approx([0.5, 0.5, 0.2])
    assert clock.now == pytest.approx(1.2)


def test_check_result_max_wait_does_not_poll_after_slow_request(
    monkeypatch: Any, mock_base_client: Mock
) -> None:
    clock = FakeClock(request_latency=2.0)
    _install_clock(monkeypatch, clock)
    mock_base_client.request.side_effect = _requests(clock, ["queued", "rendering"])
    client = VideoProjectsClient(base_client=mock_base_client)

    with pytest.raises(VideoProjectPollingTimeoutError) as exc_info:
        client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=False,
            max_wait_seconds=1,
        )

    # The initial request already used the whole budget, so no poll is sent.
    assert exc_info.value.status == "queued"
    assert mock_base_client.request.call_count == 1
    assert clock.sleeps == []


def test_check_result_can_resume_after_max_wait(
    monkeypatch: Any, mock_base_client: Mock
) -> None:
    clock = FakeClock()
    _install_clock(monkeypatch, clock)
    mock_base_client.request.side_effect = _requests(
        clock, ["queued", "rendering", "rendering", "rendering", "complete"]
    )
    client = VideoProjectsClient(base_client=mock_base_client)

    with pytest.raises(VideoProjectPollingTimeoutError) as exc_info:
        client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=False,
            max_wait_seconds=0.5,
        )

    resp = client.check_result(
        id=exc_info.value.project_id,
        wait_for_completion=True,
        download_outputs=False,
    )

    assert resp.status == "complete"
    paths = [c.kwargs["path"] for c in mock_base_client.request.call_args_list]
    assert paths == ["/v1/video-projects/xyz"] * 5


@pytest.mark.parametrize("final_status", ["complete", "error", "canceled"])
def test_check_result_max_wait_keeps_terminal_results(
    monkeypatch: Any, mock_base_client: Mock, final_status: str
) -> None:
    clock = FakeClock()
    _install_clock(monkeypatch, clock)
    mock_base_client.request.side_effect = _requests(
        clock, ["queued", "rendering", final_status]
    )
    client = VideoProjectsClient(base_client=mock_base_client)

    resp = client.check_result(
        id="xyz",
        wait_for_completion=True,
        download_outputs=False,
        max_wait_seconds=60,
    )

    assert resp.status == final_status
    assert resp.downloaded_paths is None
    assert clock.sleeps == [0.5, 0.5]


@pytest.mark.parametrize(
    "value, error",
    [
        (0, ValueError),
        (-1, ValueError),
        (float("nan"), ValueError),
        (float("inf"), ValueError),
        ("5", TypeError),
        (True, TypeError),
    ],
)
def test_check_result_rejects_invalid_max_wait(
    mock_base_client: Mock, value: Any, error: type
) -> None:
    client = VideoProjectsClient(base_client=mock_base_client)

    with pytest.raises(error, match="max_wait_seconds"):
        client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=False,
            max_wait_seconds=value,
        )

    mock_base_client.request.assert_not_called()


@pytest.mark.asyncio
async def test_async_check_result_max_wait_stops_polling_and_reports_project(
    monkeypatch: Any, mock_async_base_client: AsyncMock
) -> None:
    clock = FakeClock()
    _install_clock(monkeypatch, clock)
    mock_async_base_client.request.side_effect = _requests(
        clock, ["queued"] + ["rendering"] * 10
    )
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    with pytest.raises(VideoProjectPollingTimeoutError) as exc_info:
        await client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=True,
            max_wait_seconds=1.2,
        )

    assert exc_info.value.project_id == "xyz"
    assert exc_info.value.status == "rendering"
    assert mock_async_base_client.request.await_count == 4
    assert clock.sleeps == pytest.approx([0.5, 0.5, 0.2])


@pytest.mark.asyncio
async def test_async_check_result_can_resume_after_max_wait(
    monkeypatch: Any, mock_async_base_client: AsyncMock
) -> None:
    clock = FakeClock()
    _install_clock(monkeypatch, clock)
    mock_async_base_client.request.side_effect = _requests(
        clock, ["queued", "rendering", "rendering", "complete"]
    )
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    with pytest.raises(VideoProjectPollingTimeoutError):
        await client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=False,
            max_wait_seconds=0.5,
        )

    resp = await client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False
    )

    assert resp.status == "complete"


@pytest.mark.asyncio
@pytest.mark.parametrize("final_status", ["complete", "error", "canceled"])
async def test_async_check_result_max_wait_keeps_terminal_results(
    monkeypatch: Any, mock_async_base_client: AsyncMock, final_status: str
) -> None:
    clock = FakeClock()
    _install_clock(monkeypatch, clock)
    mock_async_base_client.request.side_effect = _requests(
        clock, ["queued", final_status]
    )
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    resp = await client.check_result(
        id="xyz",
        wait_for_completion=True,
        download_outputs=False,
        max_wait_seconds=60,
    )

    assert resp.status == final_status


@pytest.mark.asyncio
@pytest.mark.parametrize("value", [0, -2.5, float("nan"), "10"])
async def test_async_check_result_rejects_invalid_max_wait(
    mock_async_base_client: AsyncMock, value: Any
) -> None:
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    with pytest.raises((ValueError, TypeError), match="max_wait_seconds"):
        await client.check_result(
            id="xyz",
            wait_for_completion=True,
            download_outputs=False,
            max_wait_seconds=value,
        )

    mock_async_base_client.request.assert_not_called()


def test_text_to_video_generate_forwards_max_wait_to_check_result_only() -> None:
    client = TextToVideoClient(base_client=Mock())

    with (
        patch.object(
            TextToVideoClient, "create", return_value=SimpleNamespace(id="p1")
        ) as create,
        patch.object(
            VideoProjectsClient, "check_result", return_value="result"
        ) as check_result,
    ):
        client.generate(
            end_seconds=5.0, style={"prompt": "a dog"}, max_wait_seconds=12.5
        )

    assert "max_wait_seconds" not in create.call_args.kwargs
    assert check_result.call_args.kwargs["max_wait_seconds"] == 12.5


@pytest.mark.asyncio
async def test_async_text_to_video_generate_forwards_max_wait_to_check_result_only() -> (
    None
):
    client = AsyncTextToVideoClient(base_client=AsyncMock())

    with (
        patch.object(
            AsyncTextToVideoClient,
            "create",
            new_callable=AsyncMock,
            return_value=SimpleNamespace(id="p1"),
        ) as create,
        patch.object(
            AsyncVideoProjectsClient,
            "check_result",
            new_callable=AsyncMock,
            return_value="result",
        ) as check_result,
    ):
        await client.generate(
            end_seconds=5.0, style={"prompt": "a dog"}, max_wait_seconds=12.5
        )

    assert "max_wait_seconds" not in create.call_args.kwargs
    assert check_result.call_args.kwargs["max_wait_seconds"] == 12.5
