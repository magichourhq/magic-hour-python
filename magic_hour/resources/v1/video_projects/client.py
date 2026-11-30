import asyncio
import os
import pydantic
import time
import typing

from magic_hour.helpers.download import download_files_async, download_files_sync
from magic_hour.helpers.logger import get_sdk_logger
from magic_hour.helpers.polling import (
    VideoProjectPollingTimeoutError,
    polling_deadline,
    remaining_seconds,
    validate_max_wait_seconds,
)
from magic_hour.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


logger = get_sdk_logger(__name__)


class V1VideoProjectsGetResponseWithDownloads(models.V1VideoProjectsGetResponse):
    downloaded_paths: typing.Optional[typing.List[str]] = pydantic.Field(
        default=None, alias="downloaded_paths"
    )
    """
    The paths to the downloaded files.

    This field is only populated if `download_outputs` is True and the video project is complete.
    """


class VideoProjectsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def check_result(
        self,
        id: str,
        wait_for_completion: bool,
        download_outputs: bool,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
    ) -> V1VideoProjectsGetResponseWithDownloads:
        """
        Check the result of a video project with optional waiting and downloading.

        This method retrieves the status of a video project and optionally waits for completion
        and downloads the output files.

        Args:
            id: Unique ID of the video project
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided,
                the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on how long to keep polling
                when `wait_for_completion` is True. Must be a finite number greater than 0.
                The budget starts when this method is called and uses a monotonic clock.
                It bounds client-side polling only: it does not cancel the project on the
                server, and per-request HTTP timeouts still apply separately, so a status
                request in flight can finish after the deadline. If omitted, polling
                continues until the project is complete, errored or canceled.

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The video project response with optional
                downloaded file paths included

        Raises:
            VideoProjectPollingTimeoutError: If `max_wait_seconds` runs out before the
                project reaches a terminal status. The error carries `project_id` and the
                last known `status`. Call `check_result` again with the same ID to resume.
        """
        validate_max_wait_seconds(max_wait_seconds)
        deadline = polling_deadline(max_wait_seconds) if wait_for_completion else None

        api_response = self.get(id=id)
        if not wait_for_completion:
            response = V1VideoProjectsGetResponseWithDownloads(
                **api_response.model_dump()
            )
            return response

        poll_interval = float(os.getenv("MAGIC_HOUR_POLL_INTERVAL", "0.5"))

        status = api_response.status

        while status not in ["complete", "error", "canceled"]:
            if deadline is not None and remaining_seconds(deadline) <= 0:
                raise VideoProjectPollingTimeoutError(
                    project_id=id,
                    status=status,
                    max_wait_seconds=typing.cast(float, max_wait_seconds),
                    last_response=api_response,
                )
            api_response = self.get(id=id)
            status = api_response.status
            sleep_seconds = poll_interval
            if deadline is not None:
                sleep_seconds = min(
                    poll_interval, max(0.0, remaining_seconds(deadline))
                )
            time.sleep(sleep_seconds)

        if api_response.status != "complete":
            log = logger.error if api_response.status == "error" else logger.info
            log(
                f"Video project {id} has status {api_response.status}: {api_response.error}"
            )
            return V1VideoProjectsGetResponseWithDownloads(**api_response.model_dump())

        if not download_outputs:
            return V1VideoProjectsGetResponseWithDownloads(**api_response.model_dump())

        downloaded_paths = download_files_sync(
            downloads=api_response.downloads,
            download_directory=download_directory,
        )

        return V1VideoProjectsGetResponseWithDownloads(
            **api_response.model_dump(), downloaded_paths=downloaded_paths
        )

    def delete(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete video

        Permanently delete the rendered video. This action is not reversible, please be sure before deleting.

        DELETE /v1/video-projects/{id}

        Args:
            id: Unique ID of the video project. This value is returned by all of the POST APIs that create a video.
            request_options: Additional options to customize the HTTP request

        Returns:
            204

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.video_projects.delete(id="cuid-example")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/video-projects/{id}",
            auth_names=["bearerAuth"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V1VideoProjectsGetResponse:
        """
        Get video details

        Check the progress of a video project. The `downloads` field is populated after a successful render.

        **Statuses**
        - `queued` — waiting to start
        - `rendering` — in progress
        - `complete` — ready; see `downloads`
        - `error` — a failure occurred (see `error`)
        - `canceled` — user canceled
        - `draft` — not used

        GET /v1/video-projects/{id}

        Args:
            id: Unique ID of the video project. This value is returned by all of the POST APIs that create a video.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.video_projects.get(id="cuid-example")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/video-projects/{id}",
            auth_names=["bearerAuth"],
            cast_to=models.V1VideoProjectsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncVideoProjectsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def check_result(
        self,
        id: str,
        wait_for_completion: bool,
        download_outputs: bool,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
    ) -> V1VideoProjectsGetResponseWithDownloads:
        """
        Check the result of a video project with optional waiting and downloading.

        This method retrieves the status of a video project and optionally waits for completion
        and downloads the output files.

        Args:
            id: Unique ID of the video project
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided,
                the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on how long to keep polling
                when `wait_for_completion` is True. Must be a finite number greater than 0.
                The budget starts when this method is called and uses a monotonic clock.
                It bounds client-side polling only: it does not cancel the project on the
                server, and per-request HTTP timeouts still apply separately, so a status
                request in flight can finish after the deadline. If omitted, polling
                continues until the project is complete, errored or canceled.

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The video project response with optional
                downloaded file paths included

        Raises:
            VideoProjectPollingTimeoutError: If `max_wait_seconds` runs out before the
                project reaches a terminal status. The error carries `project_id` and the
                last known `status`. Call `check_result` again with the same ID to resume.
        """
        validate_max_wait_seconds(max_wait_seconds)
        deadline = polling_deadline(max_wait_seconds) if wait_for_completion else None

        api_response = await self.get(id=id)
        if not wait_for_completion:
            response = V1VideoProjectsGetResponseWithDownloads(
                **api_response.model_dump()
            )
            return response

        poll_interval = float(os.getenv("MAGIC_HOUR_POLL_INTERVAL", "0.5"))

        status = api_response.status

        while status not in ["complete", "error", "canceled"]:
            if deadline is not None and remaining_seconds(deadline) <= 0:
                raise VideoProjectPollingTimeoutError(
                    project_id=id,
                    status=status,
                    max_wait_seconds=typing.cast(float, max_wait_seconds),
                    last_response=api_response,
                )
            api_response = await self.get(id=id)
            status = api_response.status
            sleep_seconds = poll_interval
            if deadline is not None:
                sleep_seconds = min(
                    poll_interval, max(0.0, remaining_seconds(deadline))
                )
            await asyncio.sleep(sleep_seconds)

        if api_response.status != "complete":
            log = logger.error if api_response.status == "error" else logger.info
            log(
                f"Video project {id} has status {api_response.status}: {api_response.error}"
            )
            return V1VideoProjectsGetResponseWithDownloads(**api_response.model_dump())

        if not download_outputs:
            return V1VideoProjectsGetResponseWithDownloads(**api_response.model_dump())

        downloaded_paths = await download_files_async(
            downloads=api_response.downloads,
            download_directory=download_directory,
        )

        return V1VideoProjectsGetResponseWithDownloads(
            **api_response.model_dump(), downloaded_paths=downloaded_paths
        )

    async def delete(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete video

        Permanently delete the rendered video. This action is not reversible, please be sure before deleting.

        DELETE /v1/video-projects/{id}

        Args:
            id: Unique ID of the video project. This value is returned by all of the POST APIs that create a video.
            request_options: Additional options to customize the HTTP request

        Returns:
            204

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.video_projects.delete(id="cuid-example")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/video-projects/{id}",
            auth_names=["bearerAuth"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V1VideoProjectsGetResponse:
        """
        Get video details

        Check the progress of a video project. The `downloads` field is populated after a successful render.

        **Statuses**
        - `queued` — waiting to start
        - `rendering` — in progress
        - `complete` — ready; see `downloads`
        - `error` — a failure occurred (see `error`)
        - `canceled` — user canceled
        - `draft` — not used

        GET /v1/video-projects/{id}

        Args:
            id: Unique ID of the video project. This value is returned by all of the POST APIs that create a video.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.video_projects.get(id="cuid-example")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/video-projects/{id}",
            auth_names=["bearerAuth"],
            cast_to=models.V1VideoProjectsGetResponse,
            request_options=request_options or default_request_options(),
        )
