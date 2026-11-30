"""max_wait_seconds handling across every video generate() helper."""

import importlib
import inspect
import typing
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch

import pytest

VIDEO_MODULES = [
    "ai_talking_photo",
    "ai_ugc_ad",
    "ai_video_editor",
    "ai_video_translator",
    "ai_video_upscaler",
    "animation",
    "audio_to_video",
    "auto_subtitle_generator",
    "character_replace",
    "face_swap",
    "image_to_video",
    "lip_sync",
    "text_to_video",
    "video_to_video",
]


class AnyAssets(dict):  # type: ignore[type-arg]
    """Assets dict that yields a local path for any key the helper reads."""

    def __missing__(self, key: str) -> str:
        return f"local/{key}"


def _client_classes(module_name: str) -> typing.Tuple[type, type]:
    module = importlib.import_module(f"magic_hour.resources.v1.{module_name}.client")
    sync_cls = async_cls = None
    for _, cls in inspect.getmembers(module, inspect.isclass):
        if cls.__module__ != module.__name__ or not hasattr(cls, "generate"):
            continue
        if inspect.iscoroutinefunction(cls.generate):
            async_cls = cls
        else:
            sync_cls = cls
    assert sync_cls is not None and async_cls is not None, module_name
    return sync_cls, async_cls


def _required_kwargs(cls: type) -> typing.Dict[str, typing.Any]:
    kwargs: typing.Dict[str, typing.Any] = {}
    for name, param in inspect.signature(cls.generate).parameters.items():  # type: ignore[attr-defined]
        if name == "self" or param.default is not inspect.Parameter.empty:
            continue
        kwargs[name] = AnyAssets() if name == "assets" else Mock()
    return kwargs


@pytest.mark.parametrize("module_name", VIDEO_MODULES)
@pytest.mark.parametrize("invalid", [0, -1, float("nan"), "300"])
def test_generate_rejects_invalid_max_wait_before_upload_or_create(
    module_name: str, invalid: typing.Any
) -> None:
    sync_cls, _ = _client_classes(module_name)
    base_client = Mock()
    client = sync_cls(base_client=base_client)

    with (
        patch.object(sync_cls, "create") as create,
        patch(
            "magic_hour.resources.v1.files.client.FilesClient.upload_file"
        ) as upload,
        patch(
            "magic_hour.resources.v1.video_projects.client.VideoProjectsClient.check_result"
        ),
    ):
        with pytest.raises((ValueError, TypeError), match="max_wait_seconds"):
            client.generate(**_required_kwargs(sync_cls), max_wait_seconds=invalid)

    create.assert_not_called()
    upload.assert_not_called()
    base_client.request.assert_not_called()


@pytest.mark.asyncio
@pytest.mark.parametrize("module_name", VIDEO_MODULES)
async def test_async_generate_rejects_invalid_max_wait_before_upload_or_create(
    module_name: str,
) -> None:
    _, async_cls = _client_classes(module_name)
    base_client = AsyncMock()
    client = async_cls(base_client=base_client)

    with (
        patch.object(async_cls, "create", new_callable=AsyncMock) as create,
        patch(
            "magic_hour.resources.v1.files.client.AsyncFilesClient.upload_file",
            new_callable=AsyncMock,
        ) as upload,
        patch(
            "magic_hour.resources.v1.video_projects.client.AsyncVideoProjectsClient.check_result",
            new_callable=AsyncMock,
        ),
    ):
        with pytest.raises(ValueError, match="max_wait_seconds"):
            await client.generate(**_required_kwargs(async_cls), max_wait_seconds=0)

    create.assert_not_awaited()
    upload.assert_not_awaited()
    base_client.request.assert_not_called()


@pytest.mark.parametrize("module_name", VIDEO_MODULES)
def test_generate_forwards_max_wait_to_check_result_only(module_name: str) -> None:
    sync_cls, _ = _client_classes(module_name)
    client = sync_cls(base_client=Mock())

    with (
        patch.object(
            sync_cls, "create", return_value=SimpleNamespace(id="p1")
        ) as create,
        patch(
            "magic_hour.resources.v1.files.client.FilesClient.upload_file",
            return_value="api-assets/file",
        ),
        patch(
            "magic_hour.resources.v1.video_projects.client.VideoProjectsClient.check_result",
            return_value="result",
        ) as check_result,
    ):
        result = client.generate(**_required_kwargs(sync_cls), max_wait_seconds=12.5)

    assert result == "result"
    assert "max_wait_seconds" not in create.call_args.kwargs
    assert check_result.call_args.kwargs["id"] == "p1"
    assert check_result.call_args.kwargs["max_wait_seconds"] == 12.5


@pytest.mark.asyncio
@pytest.mark.parametrize("module_name", VIDEO_MODULES)
async def test_async_generate_forwards_max_wait_to_check_result_only(
    module_name: str,
) -> None:
    _, async_cls = _client_classes(module_name)
    client = async_cls(base_client=AsyncMock())

    with (
        patch.object(
            async_cls,
            "create",
            new_callable=AsyncMock,
            return_value=SimpleNamespace(id="p1"),
        ) as create,
        patch(
            "magic_hour.resources.v1.files.client.AsyncFilesClient.upload_file",
            new_callable=AsyncMock,
            return_value="api-assets/file",
        ),
        patch(
            "magic_hour.resources.v1.video_projects.client.AsyncVideoProjectsClient.check_result",
            new_callable=AsyncMock,
            return_value="result",
        ) as check_result,
    ):
        result = await client.generate(
            **_required_kwargs(async_cls), max_wait_seconds=12.5
        )

    assert result == "result"
    assert "max_wait_seconds" not in create.call_args.kwargs
    assert check_result.call_args.kwargs["id"] == "p1"
    assert check_result.call_args.kwargs["max_wait_seconds"] == 12.5


def test_video_module_list_is_complete() -> None:
    """Every helper that polls video projects must be covered above."""
    import glob
    import os

    found = sorted(
        os.path.basename(os.path.dirname(path))
        for path in glob.glob("magic_hour/resources/v1/*/client.py")
        if "VideoProjectsClient(base_client" in open(path).read()
    )
    assert found == sorted(VIDEO_MODULES)
