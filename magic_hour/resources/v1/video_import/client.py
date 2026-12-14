import typing

from magic_hour.helpers.logger import get_sdk_logger
from magic_hour.resources.v1.files.client import AsyncFilesClient, FilesClient
from magic_hour.resources.v1.video_projects.client import (
    AsyncVideoProjectsClient,
    VideoProjectsClient,
)
from magic_hour.types import models, params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


logger = get_sdk_logger(__name__)


class VideoImportClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1VideoImportGenerateBodyAssets,
        end_seconds: float,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Import video (alias for create with additional functionality).

        Upload a local video and poster image, then turn them into a completed video project. Nothing is generated and no credits are charged.

        Args:
            name: Give your video a custom name for easy identification.
            assets: Provide the assets for video import
            end_seconds: End time of your clip (seconds). Must be at least 0.1.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Video Import API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.video_import.generate(
            assets={
                "image_file_path": "path/to/poster.png",
                "video_file_path": "path/to/video.mp4",
            },
            end_seconds=5.0,
            name="My Video Import video",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        file_client = FilesClient(base_client=self._base_client)

        create_response = self.create(
            assets={
                "image_file_path": file_client.upload_file(
                    file=assets["image_file_path"]
                ),
                "video_file_path": file_client.upload_file(
                    file=assets["video_file_path"]
                ),
            },
            end_seconds=end_seconds,
            name=name,
            request_options=request_options,
        )
        logger.info(f"Video Import response: {create_response}")

        video_projects_client = VideoProjectsClient(base_client=self._base_client)
        response = video_projects_client.check_result(
            id=create_response.id,
            wait_for_completion=wait_for_completion,
            download_outputs=download_outputs,
            download_directory=download_directory,
            max_wait_seconds=max_wait_seconds,
        )

        return response

    def create(
        self,
        *,
        assets: params.V1VideoImportCreateBodyAssets,
        end_seconds: float,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1VideoImportCreateResponse:
        """
        Import Video

        Turn an uploaded video into a completed video project, so it can be downloaded and appears in the project history. Nothing is generated and no credits are charged.

        POST /v1/video-import

        Args:
            name: Give your video a custom name for easy identification.
            assets: V1VideoImportCreateBodyAssets
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.video_import.create(
            assets={"image_file_path": "string", "video_file_path": "string"},
            end_seconds=5.0,
            name="My Video Import video",
        )
        ```
        """
        _json = to_encodable(
            item={"name": name, "assets": assets, "end_seconds": end_seconds},
            dump_with=params._SerializerV1VideoImportCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/video-import",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1VideoImportCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncVideoImportClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1VideoImportGenerateBodyAssets,
        end_seconds: float,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Import video (alias for create with additional functionality).

        Upload a local video and poster image, then turn them into a completed video project. Nothing is generated and no credits are charged.

        Args:
            name: Give your video a custom name for easy identification.
            assets: Provide the assets for video import
            end_seconds: End time of your clip (seconds). Must be at least 0.1.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Video Import API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.video_import.generate(
            assets={
                "image_file_path": "path/to/poster.png",
                "video_file_path": "path/to/video.mp4",
            },
            end_seconds=5.0,
            name="My Video Import video",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        file_client = AsyncFilesClient(base_client=self._base_client)

        create_response = await self.create(
            assets={
                "image_file_path": await file_client.upload_file(
                    file=assets["image_file_path"]
                ),
                "video_file_path": await file_client.upload_file(
                    file=assets["video_file_path"]
                ),
            },
            end_seconds=end_seconds,
            name=name,
            request_options=request_options,
        )
        logger.info(f"Video Import response: {create_response}")

        video_projects_client = AsyncVideoProjectsClient(base_client=self._base_client)
        response = await video_projects_client.check_result(
            id=create_response.id,
            wait_for_completion=wait_for_completion,
            download_outputs=download_outputs,
            download_directory=download_directory,
            max_wait_seconds=max_wait_seconds,
        )

        return response

    async def create(
        self,
        *,
        assets: params.V1VideoImportCreateBodyAssets,
        end_seconds: float,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1VideoImportCreateResponse:
        """
        Import Video

        Turn an uploaded video into a completed video project, so it can be downloaded and appears in the project history. Nothing is generated and no credits are charged.

        POST /v1/video-import

        Args:
            name: Give your video a custom name for easy identification.
            assets: V1VideoImportCreateBodyAssets
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.video_import.create(
            assets={"image_file_path": "string", "video_file_path": "string"},
            end_seconds=5.0,
            name="My Video Import video",
        )
        ```
        """
        _json = to_encodable(
            item={"name": name, "assets": assets, "end_seconds": end_seconds},
            dump_with=params._SerializerV1VideoImportCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/video-import",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1VideoImportCreateResponse,
            request_options=request_options or default_request_options(),
        )
