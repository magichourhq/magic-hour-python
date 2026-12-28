import typing

from magic_hour.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)
from magic_hour.types import models, params


class VideoImportClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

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
            assets={
                "image_file_path": "api-assets/id/1234.png",
                "video_file_path": "api-assets/id/1234.mp4",
            },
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
            assets={
                "image_file_path": "api-assets/id/1234.png",
                "video_file_path": "api-assets/id/1234.mp4",
            },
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
