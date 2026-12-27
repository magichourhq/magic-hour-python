import errno
import os
from contextlib import ExitStack
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from typing import Union, List
from urllib.parse import urlparse
import httpx
from magic_hour.types import models
import logging

logger = logging.getLogger(__name__)


def _compute_download_path(
    url: str, download_directory: Union[str, None] = None
) -> str:
    url_path = urlparse(url).path
    filename = Path(url_path).name
    if not filename or filename == "..":
        raise ValueError("Download URL must include a filename")
    if download_directory:
        return os.path.join(download_directory, filename)
    return filename


def _stage_download(download_path: str, stack: ExitStack) -> Path:
    directory = Path(download_path).parent
    directory.mkdir(parents=True, exist_ok=True)
    temporary_directory = stack.enter_context(
        TemporaryDirectory(prefix=".magic-hour-", dir=directory)
    )
    return Path(temporary_directory) / "download"


def _publish_file(staged_path: Path, candidate: str) -> None:
    if os.name == "nt":
        # On Windows, rename fails if the destination already exists.
        try:
            os.rename(staged_path, candidate)
        except PermissionError as error:
            # Network folders can report an existing file as access denied.
            if os.path.lexists(candidate):
                raise FileExistsError(candidate) from error
            raise
        return

    try:
        os.link(staged_path, candidate)
        return
    except OSError as error:
        if error.errno not in {
            errno.EMLINK, errno.ENOSYS, errno.ENOTSUP, errno.EOPNOTSUPP,
            errno.EPERM, errno.EXDEV,
        }:
            raise

    # The network transfer is complete before an exclusive local copy begins.
    with staged_path.open("rb") as source:
        output = open(candidate, "xb")
        try:
            with output:
                copyfileobj(source, output)
        except BaseException:
            Path(candidate).unlink(missing_ok=True)
            raise


def _publish_download(staged_path: Path, download_path: str) -> str:
    path = Path(download_path)
    candidate = download_path
    suffix = 0
    while True:
        try:
            _publish_file(staged_path, candidate)
        except FileExistsError:
            suffix += 1
            candidate = str(path.with_name(f"{path.stem}_{suffix}{path.suffix}"))
            continue
        return candidate


def download_files_sync(
    downloads: Union[
        List[models.V1ImageProjectsGetResponseDownloadsItem],
        List[models.V1VideoProjectsGetResponseDownloadsItem],
        List[models.V1AudioProjectsGetResponseDownloadsItem],
    ],
    download_directory: Union[str, None] = None,
) -> List[str]:
    downloaded_paths: List[str] = []

    for download in downloads:
        with ExitStack() as stack:
            with (
                httpx.Client() as http_client,
                http_client.stream("GET", download.url) as download_response,
            ):
                download_response.raise_for_status()
                download_path = _compute_download_path(download.url, download_directory)
                staged_path = _stage_download(download_path, stack)
                with staged_path.open("xb") as file:
                    for chunk in download_response.iter_bytes():
                        file.write(chunk)

            download_path = _publish_download(staged_path, download_path)
        downloaded_paths.append(download_path)
        logger.info(f"Downloaded file saved as: {download_path}")

    return downloaded_paths


async def download_files_async(
    downloads: Union[
        List[models.V1ImageProjectsGetResponseDownloadsItem],
        List[models.V1VideoProjectsGetResponseDownloadsItem],
        List[models.V1AudioProjectsGetResponseDownloadsItem],
    ],
    download_directory: Union[str, None] = None,
) -> List[str]:
    downloaded_paths: List[str] = []

    for download in downloads:
        with ExitStack() as stack:
            async with (
                httpx.AsyncClient() as http_client,
                http_client.stream("GET", download.url) as download_response,
            ):
                download_response.raise_for_status()
                download_path = _compute_download_path(download.url, download_directory)
                staged_path = _stage_download(download_path, stack)
                with staged_path.open("xb") as file:
                    async for chunk in download_response.aiter_bytes():
                        file.write(chunk)

            download_path = _publish_download(staged_path, download_path)
        downloaded_paths.append(download_path)
        logger.info(f"Downloaded file saved as: {download_path}")

    return downloaded_paths
