import asyncio
import datetime
import importlib
import inspect
import re
import pytest
import httpx
from contextlib import asynccontextmanager, contextmanager
from pathlib import Path
from types import SimpleNamespace
from typing import Any, AsyncIterator, Generator, Iterator, Literal, Union, List
from unittest.mock import Mock, AsyncMock

from magic_hour.types import models
from magic_hour.resources.v1.audio_projects.client import (
    AsyncAudioProjectsClient,
    AudioProjectsClient,
)
from magic_hour.resources.v1.image_projects.client import (
    AsyncImageProjectsClient,
    ImageProjectsClient,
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
            self.cookies = httpx.Cookies()

        def __enter__(self) -> "MockClient":
            return self

        def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
            pass

        @contextmanager
        def stream(self, method: str, url: str) -> Iterator[httpx.Response]:
            yield mock_response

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
            self.cookies = httpx.Cookies()

        async def __aenter__(self) -> "MockAsyncClient":
            return self

        async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
            pass

        @asynccontextmanager
        async def stream(self, method: str, url: str) -> AsyncIterator[httpx.Response]:
            yield mock_response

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


def _fake_time(monkeypatch: Any) -> List[float]:
    now = [0.0]
    sleeps: List[float] = []

    def sleep(seconds: float) -> None:
        sleeps.append(seconds)
        now[0] += seconds

    monkeypatch.setattr(
        "magic_hour.resources.v1.video_projects.client.time",
        SimpleNamespace(monotonic=lambda: now[0], sleep=sleep),
    )
    monkeypatch.setattr("asyncio.sleep", AsyncMock(side_effect=sleep))
    return sleeps


def _responses(*statuses: Any) -> List[DummyResponse]:
    return [DummyResponse(status=s) for s in statuses]


def _wait(client: VideoProjectsClient, **kwargs: Any) -> Any:
    return client.check_result(
        id="xyz", wait_for_completion=True, download_outputs=False, **kwargs
    )


def test_check_result_max_wait_returns_latest_response_and_can_resume(
    monkeypatch: Any, mock_base_client: Mock
) -> None:
    sleeps = _fake_time(monkeypatch)
    mock_base_client.request.side_effect = _responses(
        "queued", "rendering", "rendering", "rendering", "complete"
    )
    client = VideoProjectsClient(base_client=mock_base_client)

    resp = _wait(client, max_wait_seconds=1.2)

    assert resp.id == "test-id"
    assert resp.status == "rendering"
    assert resp.downloaded_paths is None
    # Initial check plus three polls; the last sleep is capped to the budget left.
    assert mock_base_client.request.call_count == 4
    assert sleeps == pytest.approx([0.5, 0.5, 0.2])
    assert _wait(client).status == "complete"


@pytest.mark.parametrize("value", [0, -1])
def test_check_result_ignores_max_wait_not_greater_than_zero(
    monkeypatch: Any, mock_base_client: Mock, value: float
) -> None:
    sleeps = _fake_time(monkeypatch)
    mock_base_client.request.side_effect = _responses("queued", "rendering", "complete")
    client = VideoProjectsClient(base_client=mock_base_client)

    assert _wait(client, max_wait_seconds=value).status == "complete"
    assert sleeps == [0.5, 0.5]


def test_check_result_max_wait_falls_back_to_env(
    monkeypatch: Any, mock_base_client: Mock
) -> None:
    _fake_time(monkeypatch)
    monkeypatch.setenv("MAGIC_HOUR_MAX_WAIT_SECONDS", "1.2")
    mock_base_client.request.side_effect = _responses(
        "queued", "rendering", "rendering", "rendering"
    )
    client = VideoProjectsClient(base_client=mock_base_client)

    assert _wait(client).status == "rendering"


@pytest.mark.asyncio
async def test_async_check_result_max_wait_returns_latest_response(
    monkeypatch: Any, mock_async_base_client: AsyncMock
) -> None:
    _fake_time(monkeypatch)
    mock_async_base_client.request.side_effect = _responses(
        "queued", "rendering", "rendering", "rendering"
    )
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    resp = await client.check_result(
        id="xyz",
        wait_for_completion=True,
        download_outputs=False,
        max_wait_seconds=1.2,
    )

    assert resp.status == "rendering"


@pytest.mark.parametrize("wait", [False, True])
@pytest.mark.parametrize("value", ["", "abc"])
def test_check_result_ignores_invalid_max_wait_env(
    monkeypatch: Any, mock_base_client: Mock, value: str, wait: bool
) -> None:
    _fake_time(monkeypatch)
    monkeypatch.setenv("MAGIC_HOUR_MAX_WAIT_SECONDS", value)
    mock_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]
    client = VideoProjectsClient(base_client=mock_base_client)

    resp = client.check_result(
        id="xyz", wait_for_completion=wait, download_outputs=False
    )

    assert resp.id == "test-id"
    assert resp.status == ("complete" if wait else "queued")


@pytest.mark.asyncio
@pytest.mark.parametrize("wait", [False, True])
@pytest.mark.parametrize("value", ["", "abc"])
async def test_async_check_result_ignores_invalid_max_wait_env(
    monkeypatch: Any, mock_async_base_client: AsyncMock, value: str, wait: bool
) -> None:
    _fake_time(monkeypatch)
    monkeypatch.setenv("MAGIC_HOUR_MAX_WAIT_SECONDS", value)
    mock_async_base_client.request.side_effect = [
        DummyResponse(status="queued"),
        DummyResponse(status="complete"),
    ]
    client = AsyncVideoProjectsClient(base_client=mock_async_base_client)

    resp = await client.check_result(
        id="xyz", wait_for_completion=wait, download_outputs=False
    )

    assert resp.id == "test-id"
    assert resp.status == ("complete" if wait else "queued")


VIDEO_MODULES = (
    "ai_talking_photo ai_ugc_ad ai_video_editor ai_video_translator "
    "ai_video_upscaler animation audio_to_video auto_subtitle_generator "
    "character_replace face_swap image_to_video lip_sync text_to_video "
    "video_to_video "
    "ai_clothes_changer ai_face_editor ai_gif_generator ai_headshot_generator "
    "ai_image_editor ai_image_generator ai_image_upscaler ai_meme_generator "
    "ai_music_generator ai_qr_code_generator ai_voice_cloner ai_voice_generator "
    "body_swap face_swap_photo head_swap image_background_remover "
    "photo_colorizer"
).split()
UPLOAD = "magic_hour.resources.v1.files.client.{}FilesClient.upload_file"


class AnyAssets(dict):  # type: ignore[type-arg]
    def __missing__(self, key: str) -> str:
        return f"local/{key}"


def _generate_args(name: str) -> Any:
    module = importlib.import_module(f"magic_hour.resources.v1.{name}.client")
    sync_cls, async_cls = sorted(
        (
            c
            for _, c in inspect.getmembers(module, inspect.isclass)
            if hasattr(c, "generate")
        ),
        key=lambda c: inspect.iscoroutinefunction(c.generate),
    )
    params = inspect.signature(sync_cls.generate).parameters.values()
    required = {
        p.name: AnyAssets() if p.name == "assets" else Mock()
        for p in params
        if p.name != "self" and p.default is p.empty
    }
    return sync_cls, async_cls, required


@pytest.mark.parametrize("name", VIDEO_MODULES)
def test_generate_forwards_max_wait_to_check_result(
    monkeypatch: Any, name: str
) -> None:
    cls, _, kwargs = _generate_args(name)
    create, check_result = Mock(return_value=SimpleNamespace(id="p1")), Mock()
    monkeypatch.setattr(cls, "create", create)
    for client in (VideoProjectsClient, ImageProjectsClient, AudioProjectsClient):
        monkeypatch.setattr(client, "check_result", check_result)
    monkeypatch.setattr(UPLOAD.format(""), Mock(return_value="api-assets/f"))

    cls(base_client=Mock()).generate(**kwargs, max_wait_seconds=9)

    assert "max_wait_seconds" not in create.call_args.kwargs
    assert check_result.call_args.kwargs["max_wait_seconds"] == 9


@pytest.mark.asyncio
@pytest.mark.parametrize("name", VIDEO_MODULES)
async def test_async_generate_forwards_max_wait_to_check_result(
    monkeypatch: Any, name: str
) -> None:
    _, cls, kwargs = _generate_args(name)
    create = AsyncMock(return_value=SimpleNamespace(id="p1"))
    check_result = AsyncMock()
    monkeypatch.setattr(cls, "create", create)
    for client in (
        AsyncVideoProjectsClient,
        AsyncImageProjectsClient,
        AsyncAudioProjectsClient,
    ):
        monkeypatch.setattr(client, "check_result", check_result)
    monkeypatch.setattr(UPLOAD.format("Async"), AsyncMock(return_value="api-assets/f"))

    await cls(base_client=AsyncMock()).generate(**kwargs, max_wait_seconds=9)

    assert "max_wait_seconds" not in create.call_args.kwargs
    assert check_result.call_args.kwargs["max_wait_seconds"] == 9


def test_modules_cover_every_polling_helper() -> None:
    root = Path(__file__).parents[1]
    found = [
        p.parent.name
        for p in sorted(root.glob("*/client.py"))
        if re.search(r"(Video|Image|Audio)ProjectsClient\(base_client", p.read_text())
    ]
    assert found == sorted(VIDEO_MODULES)
