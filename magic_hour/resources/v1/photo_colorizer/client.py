import copy
import typing

from magic_hour.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)
from magic_hour.helpers.logger import get_sdk_logger
from magic_hour.resources.v1.files.client import AsyncFilesClient, FilesClient
from magic_hour.resources.v1.image_projects.client import (
    AsyncImageProjectsClient,
    ImageProjectsClient,
)
from magic_hour.types import models, params


logger = get_sdk_logger(__name__)


class PhotoColorizerClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1PhotoColorizerGenerateBodyAssets,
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
        Generate colorized photo (alias for create with additional functionality).

        Colorize image. Each image costs 5 credits.

        Args:
            name: The name of image. This value is mainly used for your own identification of the image.
            assets: Provide the assets for photo colorization
            wait_for_completion: Whether to wait for the image project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1ImageProjectsGetResponseWithDownloads: The response from the Photo Colorizer API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.photo_colorizer.generate(
            assets={"image_file_path": "path/to/black_white_photo.jpg"},
            name="Colorized Photo",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        file_client = FilesClient(base_client=self._base_client)

        image_file_path = assets["image_file_path"]
        assets["image_file_path"] = file_client.upload_file(file=image_file_path)

        create_response = self.create(
            assets=assets, name=name, request_options=request_options
        )
        logger.info(f"Photo Colorizer response: {create_response}")

        image_projects_client = ImageProjectsClient(base_client=self._base_client)
        response = image_projects_client.check_result(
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
        assets: params.V1PhotoColorizerCreateBodyAssets,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1PhotoColorizerCreateResponse:
        """
        Photo Colorizer

        Colorize image. Each image costs 10 credits.

        POST /v1/photo-colorizer

        Args:
            name: Give your image a custom name for easy identification.
            assets: Provide the assets for photo colorization
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.photo_colorizer.create(
            assets={"image_file_path": "api-assets/id/1234.png"},
            name="My Photo Colorizer image",
        )
        ```
        """
        _json = to_encodable(
            item={"name": name, "assets": assets},
            dump_with=params._SerializerV1PhotoColorizerCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/photo-colorizer",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1PhotoColorizerCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncPhotoColorizerClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1PhotoColorizerGenerateBodyAssets,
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
        Generate colorized photo (alias for create with additional functionality).

        Colorize image. Each image costs 5 credits.

        Args:
            name: The name of image. This value is mainly used for your own identification of the image.
            assets: Provide the assets for photo colorization
            wait_for_completion: Whether to wait for the image project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1ImageProjectsGetResponseWithDownloads: The response from the Photo Colorizer API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.photo_colorizer.generate(
            assets={"image_file_path": "path/to/black_white_photo.jpg"},
            name="Colorized Photo",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        file_client = AsyncFilesClient(base_client=self._base_client)

        image_file_path = assets["image_file_path"]
        assets["image_file_path"] = await file_client.upload_file(file=image_file_path)

        create_response = await self.create(
            assets=assets, name=name, request_options=request_options
        )
        logger.info(f"Photo Colorizer response: {create_response}")

        image_projects_client = AsyncImageProjectsClient(base_client=self._base_client)
        response = await image_projects_client.check_result(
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
        assets: params.V1PhotoColorizerCreateBodyAssets,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1PhotoColorizerCreateResponse:
        """
        Photo Colorizer

        Colorize image. Each image costs 10 credits.

        POST /v1/photo-colorizer

        Args:
            name: Give your image a custom name for easy identification.
            assets: Provide the assets for photo colorization
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.photo_colorizer.create(
            assets={"image_file_path": "api-assets/id/1234.png"},
            name="My Photo Colorizer image",
        )
        ```
        """
        _json = to_encodable(
            item={"name": name, "assets": assets},
            dump_with=params._SerializerV1PhotoColorizerCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/photo-colorizer",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1PhotoColorizerCreateResponse,
            request_options=request_options or default_request_options(),
        )
