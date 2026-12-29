import os
from contextlib import contextmanager
from pathlib import Path
from typing import BinaryIO, Iterator, List, Union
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


@contextmanager
def _open_download(download_path: str) -> Iterator[BinaryIO]:
    path = Path(download_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    candidate = download_path
    suffix = 0
    while True:
        try:
            file = open(candidate, "xb")
            break
        except FileExistsError:
            suffix += 1
            candidate = str(path.with_name(f"{path.stem}_{suffix}{path.suffix}"))
    try:
        with file:
            yield file
    except BaseException:
        Path(candidate).unlink(missing_ok=True)
        raise


def download_files_sync(
    downloads: Union[
        List[models.V1ImageProjectsGetResponseDownloadsItem],
        List[models.V1VideoProjectsGetResponseDownloadsItem],
        List[models.V1AudioProjectsGetResponseDownloadsItem],
    ],
    download_directory: Union[str, None] = None,
) -> List[str]:
    downloaded_paths: List[str] = []

    if not downloads:
        return downloaded_paths

    with httpx.Client() as http_client:
        for download in downloads:
            http_client.cookies.clear()
            with http_client.stream("GET", download.url) as download_response:
                download_response.raise_for_status()

                download_path = _compute_download_path(
                    download.url, download_directory=download_directory
                )

                with _open_download(download_path) as file:
                    for chunk in download_response.iter_bytes():
                        file.write(chunk)

                download_path = file.name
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

    if not downloads:
        return downloaded_paths

    async with httpx.AsyncClient() as http_client:
        for download in downloads:
            http_client.cookies.clear()
            async with http_client.stream("GET", download.url) as download_response:
                download_response.raise_for_status()

                download_path = _compute_download_path(
                    download.url, download_directory=download_directory
                )

                with _open_download(download_path) as file:
                    async for chunk in download_response.aiter_bytes():
                        file.write(chunk)

                download_path = file.name
                downloaded_paths.append(download_path)

                logger.info(f"Downloaded file saved as: {download_path}")

    return downloaded_paths
