import typing
import typing_extensions

from magic_hour.helpers.logger import get_sdk_logger
from magic_hour.helpers.polling import validate_max_wait_seconds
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


class CharacterReplaceClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1CharacterReplaceGenerateBodyAssets,
        end_seconds: float,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1CharacterReplaceCreateBodyStyle],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "kling-3.0", "kling-4.0", "minimax-h3", "wan-animate"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate character replace video (alias for create with additional functionality).

        Create a Character Replace video. Credits are only charged for the frames that actually render.

        Args:
            model: Model to use. Defaults to `wan-animate`.

        * **`wan-animate`**: 480p, 720p. Supports `points` subject selection.
        * **`kling-3.0`**: 720p, 1080p. Clips of 3–10 seconds in `replace` mode or 3–30 seconds in `animate` mode. Picks the main person automatically, so `points` are rejected.
            name: Give your video a custom name for easy identification.
            resolution: Output video resolution. Must be supported by `model`. Defaults to the lowest resolution available on your plan for that model.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            style: Optional style controls for replace vs animate mode and subject selection.
            assets: Source video and reference character image for the job.
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on polling when `wait_for_completion` is True. Raises VideoProjectPollingTimeoutError when it runs out; the project keeps running and can be resumed with `client.v1.video_projects.check_result`.
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Character Replace API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.character_replace.generate(
            assets={
                "image_file_path": "path/to/image.png",
                "video_file_path": "path/to/video.mp4",
            },
            end_seconds=5.0,
            model="wan-animate",
            name="My Character Replace video",
            resolution="480p",
            start_seconds=0.0,
            style={"mode": "replace", "selection_mode": "auto"},
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """
        validate_max_wait_seconds(max_wait_seconds)

        file_client = FilesClient(base_client=self._base_client)

        image_file_path = assets["image_file_path"]
        video_file_path = assets["video_file_path"]
        assets["image_file_path"] = file_client.upload_file(file=image_file_path)
        assets["video_file_path"] = file_client.upload_file(file=video_file_path)

        create_response = self.create(
            assets=assets,
            end_seconds=end_seconds,
            name=name,
            resolution=resolution,
            start_seconds=start_seconds,
            style=style,
            model=model,
            request_options=request_options,
        )
        logger.info(f"Character Replace response: {create_response}")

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
        assets: params.V1CharacterReplaceCreateBodyAssets,
        end_seconds: float,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "kling-3.0", "kling-4.0", "minimax-h3", "wan-animate"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1CharacterReplaceCreateBodyStyle],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1CharacterReplaceCreateResponse:
        """
        Character Replace

        Recast a subject in existing footage or transfer its motion onto a reference character. Supply assets.video_file_path, assets.image_file_path and the selected start_seconds/end_seconds interval. style.mode replace substitutes the subject in the source scene; animate transfers the performance onto the reference image's character and composition. For face-only identity changes that retain the source body and clothing, use Face Swap Video instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for model-dependent duration, resolution, prompt direction and subject-selection controls. Review the intended subject, character likeness, action timing and scene continuity.

        POST /v1/character-replace

        Args:
            model: Model to use. Defaults to `wan-animate`.

        * **`wan-animate`**: 480p, 720p. Supports `points` subject selection.
        * **`kling-3.0`**: 720p, 1080p. Clips of 3–30 seconds in `animate` mode or 3–10 seconds in `replace` mode. Picks the main person automatically, so `points` are rejected.
        * **`kling-4.0`**: 720p, 1080p. Clips of 3–30 seconds in `replace` mode. Picks the main person automatically, so `points` are rejected.
        * **`minimax-h3`**: 480p, 720p, 1080p. Clips of 1–60 seconds in `animate` mode or 1–30 seconds in `replace` mode. Subject `points` are `replace`-only; `animate` with `selection_mode` `point` returns 422, and with `auto` or no `selection_mode` the points are ignored.
            name: Give your video a custom name for easy identification.
            resolution: Output video resolution. Must be supported by `model`. Defaults to the lowest resolution available on your plan for that model.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            style: Optional style controls for replace vs animate mode and subject selection.
            assets: Source video and reference character image for the job.
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.character_replace.create(
            assets={
                "image_file_path": "api-assets/id/5678.png",
                "video_file_path": "api-assets/id/1234.mp4",
            },
            end_seconds=5.0,
            model="wan-animate",
            name="My Character Replace video",
            resolution="480p",
            start_seconds=0.0,
            style={"mode": "replace", "selection_mode": "auto"},
        )
        ```
        """
        _json = to_encodable(
            item={
                "model": model,
                "name": name,
                "resolution": resolution,
                "start_seconds": start_seconds,
                "style": style,
                "assets": assets,
                "end_seconds": end_seconds,
            },
            dump_with=params._SerializerV1CharacterReplaceCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/character-replace",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1CharacterReplaceCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncCharacterReplaceClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1CharacterReplaceGenerateBodyAssets,
        end_seconds: float,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1CharacterReplaceCreateBodyStyle],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "kling-3.0", "kling-4.0", "minimax-h3", "wan-animate"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate character replace video (alias for create with additional functionality).

        Create a Character Replace video. Credits are only charged for the frames that actually render.

        Args:
            model: Model to use. Defaults to `wan-animate`.

        * **`wan-animate`**: 480p, 720p. Supports `points` subject selection.
        * **`kling-3.0`**: 720p, 1080p. Clips of 3–10 seconds in `replace` mode or 3–30 seconds in `animate` mode. Picks the main person automatically, so `points` are rejected.
            name: Give your video a custom name for easy identification.
            resolution: Output video resolution. Must be supported by `model`. Defaults to the lowest resolution available on your plan for that model.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            style: Optional style controls for replace vs animate mode and subject selection.
            assets: Source video and reference character image for the job.
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on polling when `wait_for_completion` is True. Raises VideoProjectPollingTimeoutError when it runs out; the project keeps running and can be resumed with `client.v1.video_projects.check_result`.
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Character Replace API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.character_replace.generate(
            assets={
                "image_file_path": "path/to/image.png",
                "video_file_path": "path/to/video.mp4",
            },
            end_seconds=5.0,
            model="wan-animate",
            name="My Character Replace video",
            resolution="480p",
            start_seconds=0.0,
            style={"mode": "replace", "selection_mode": "auto"},
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """
        validate_max_wait_seconds(max_wait_seconds)

        file_client = AsyncFilesClient(base_client=self._base_client)

        image_file_path = assets["image_file_path"]
        video_file_path = assets["video_file_path"]
        assets["image_file_path"] = await file_client.upload_file(file=image_file_path)
        assets["video_file_path"] = await file_client.upload_file(file=video_file_path)

        create_response = await self.create(
            assets=assets,
            end_seconds=end_seconds,
            name=name,
            resolution=resolution,
            start_seconds=start_seconds,
            style=style,
            model=model,
            request_options=request_options,
        )
        logger.info(f"Character Replace response: {create_response}")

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
        assets: params.V1CharacterReplaceCreateBodyAssets,
        end_seconds: float,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "kling-3.0", "kling-4.0", "minimax-h3", "wan-animate"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1CharacterReplaceCreateBodyStyle],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1CharacterReplaceCreateResponse:
        """
        Character Replace

        Recast a subject in existing footage or transfer its motion onto a reference character. Supply assets.video_file_path, assets.image_file_path and the selected start_seconds/end_seconds interval. style.mode replace substitutes the subject in the source scene; animate transfers the performance onto the reference image's character and composition. For face-only identity changes that retain the source body and clothing, use Face Swap Video instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for model-dependent duration, resolution, prompt direction and subject-selection controls. Review the intended subject, character likeness, action timing and scene continuity.

        POST /v1/character-replace

        Args:
            model: Model to use. Defaults to `wan-animate`.

        * **`wan-animate`**: 480p, 720p. Supports `points` subject selection.
        * **`kling-3.0`**: 720p, 1080p. Clips of 3–30 seconds in `animate` mode or 3–10 seconds in `replace` mode. Picks the main person automatically, so `points` are rejected.
        * **`kling-4.0`**: 720p, 1080p. Clips of 3–30 seconds in `replace` mode. Picks the main person automatically, so `points` are rejected.
        * **`minimax-h3`**: 480p, 720p, 1080p. Clips of 1–60 seconds in `animate` mode or 1–30 seconds in `replace` mode. Subject `points` are `replace`-only; `animate` with `selection_mode` `point` returns 422, and with `auto` or no `selection_mode` the points are ignored.
            name: Give your video a custom name for easy identification.
            resolution: Output video resolution. Must be supported by `model`. Defaults to the lowest resolution available on your plan for that model.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            style: Optional style controls for replace vs animate mode and subject selection.
            assets: Source video and reference character image for the job.
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.character_replace.create(
            assets={
                "image_file_path": "api-assets/id/5678.png",
                "video_file_path": "api-assets/id/1234.mp4",
            },
            end_seconds=5.0,
            model="wan-animate",
            name="My Character Replace video",
            resolution="480p",
            start_seconds=0.0,
            style={"mode": "replace", "selection_mode": "auto"},
        )
        ```
        """
        _json = to_encodable(
            item={
                "model": model,
                "name": name,
                "resolution": resolution,
                "start_seconds": start_seconds,
                "style": style,
                "assets": assets,
                "end_seconds": end_seconds,
            },
            dump_with=params._SerializerV1CharacterReplaceCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/character-replace",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1CharacterReplaceCreateResponse,
            request_options=request_options or default_request_options(),
        )
