import copy
import typing
import typing_extensions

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
from magic_hour.resources.v1.video_projects.client import (
    AsyncVideoProjectsClient,
    VideoProjectsClient,
)
from magic_hour.types import models, params


logger = get_sdk_logger(__name__)


class FaceSwapClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1FaceSwapGenerateBodyAssets,
        end_seconds: float,
        start_seconds: float,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1FaceSwapCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "4k", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate face swap video (alias for create with additional functionality).

        Create a Face Swap video. The estimated frame cost is calculated using 30 FPS. This amount is deducted from your account balance when a video is queued. Once the video is complete, the cost will be updated based on the actual number of frames rendered.

        Args:
            height: `height` is deprecated and no longer influences the output video's resolution.
            name: The name of video. This value is mainly used for your own identification of the video.
            width: `width` is deprecated and no longer influences the output video's resolution.
            assets: Provide the assets for face swap. For video, The `video_source` field determines whether `video_file_path` or `youtube_url` field is used
            end_seconds: The end time of the input video in seconds. This value is used to trim the input video. The value must be greater than 0.1, and more than the start_seconds.
            start_seconds: The start time of the input video in seconds. This value is used to trim the input video. The value must be greater than 0.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Face Swap API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.face_swap.generate(
            assets={
                "face_swap_mode": "all-faces",
                "video_file_path": "path/to/video.mp4",
                "video_source": "file",
                "image_file_path": "path/to/image.png",
            },
            end_seconds=5.0,
            start_seconds=0.0,
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        if "face_mappings" in assets:
            face_mappings = assets["face_mappings"]
            assets["face_mappings"] = (
                [copy.copy(face_mapping) for face_mapping in face_mappings]
                if face_mappings
                else copy.copy(face_mappings)
            )

        file_client = FilesClient(base_client=self._base_client)

        # Upload image file if provided (required for all-faces mode)
        if "image_file_path" in assets and assets["image_file_path"]:
            image_file_path = assets["image_file_path"]
            assets["image_file_path"] = file_client.upload_file(file=image_file_path)

        # Upload video file if video_source is "file" and video_file_path is provided
        if (
            assets.get("video_source") == "file"
            and "video_file_path" in assets
            and assets["video_file_path"]
        ):
            video_file_path = assets["video_file_path"]
            assets["video_file_path"] = file_client.upload_file(file=video_file_path)

        # Upload face mappings if present
        if "face_mappings" in assets and assets["face_mappings"]:
            for face_mapping in assets["face_mappings"]:
                if "new_face" in face_mapping and face_mapping["new_face"]:
                    new_face_file_path = face_mapping["new_face"]
                    face_mapping["new_face"] = file_client.upload_file(
                        file=new_face_file_path
                    )

        create_response = self.create(
            assets=assets,
            end_seconds=end_seconds,
            start_seconds=start_seconds,
            height=height,
            name=name,
            style=style,
            width=width,
            resolution=resolution,
            request_options=request_options,
        )
        logger.info(f"Face Swap response: {create_response}")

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
        assets: params.V1FaceSwapCreateBodyAssets,
        end_seconds: float,
        start_seconds: float,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "4k", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1FaceSwapCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1FaceSwapCreateResponse:
        """
        Face Swap Video

        Replace facial identity in an existing video while retaining the source body, clothing, scene and performance. Supply assets.video_source, the matching video_file_path or youtube_url, and start_seconds/end_seconds. Use a replacement image for all-faces mode, or detected-face mappings for individual-faces mode. For whole-character recasting or motion transfer to a reference character, use Character Replace instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for face selection, version and plan constraints. Review identity, occlusions, temporal stability and whether other people remain unchanged.

        POST /v1/face-swap

        Args:
            height: `height` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            name: Give your video a custom name for easy identification.
            resolution: Defaults to 480p. 720p and higher require a paid plan, a qualifying credit pack purchase or a successful Auto Reload. Each started second is billed at the selected resolution. The source video limits output resolution.
            style: Style of the face swap video.
            width: `width` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            assets: Provide the assets for face swap. For video, The `video_source` field determines whether `video_file_path` or `youtube_url` field is used
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds and no later than the end of the video.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.face_swap.create(
            assets={
                "face_swap_mode": "all-faces",
                "image_file_path": "api-assets/id/1234.png",
                "video_file_path": "api-assets/id/1234.mp4",
                "video_source": "file",
            },
            end_seconds=5.0,
            start_seconds=0.0,
            name="My Face Swap video",
            resolution="480p",
            style={"version": "default"},
        )
        ```
        """
        _json = to_encodable(
            item={
                "height": height,
                "name": name,
                "resolution": resolution,
                "style": style,
                "width": width,
                "assets": assets,
                "end_seconds": end_seconds,
                "start_seconds": start_seconds,
            },
            dump_with=params._SerializerV1FaceSwapCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/face-swap",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1FaceSwapCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncFaceSwapClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1FaceSwapGenerateBodyAssets,
        end_seconds: float,
        start_seconds: float,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1FaceSwapCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "4k", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate face swap video (alias for create with additional functionality).

        Create a Face Swap video. The estimated frame cost is calculated using 30 FPS. This amount is deducted from your account balance when a video is queued. Once the video is complete, the cost will be updated based on the actual number of frames rendered.

        Args:
            height: `height` is deprecated and no longer influences the output video's resolution.
            name: The name of video. This value is mainly used for your own identification of the video.
            width: `width` is deprecated and no longer influences the output video's resolution.
            assets: Provide the assets for face swap. For video, The `video_source` field determines whether `video_file_path` or `youtube_url` field is used
            end_seconds: The end time of the input video in seconds. This value is used to trim the input video. The value must be greater than 0.1, and more than the start_seconds.
            start_seconds: The start time of the input video in seconds. This value is used to trim the input video. The value must be greater than 0.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Face Swap API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.face_swap.generate(
            assets={
                "face_swap_mode": "all-faces",
                "video_file_path": "path/to/video.mp4",
                "video_source": "file",
                "image_file_path": "path/to/image.png",
            },
            end_seconds=5.0,
            start_seconds=0.0,
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        if "face_mappings" in assets:
            face_mappings = assets["face_mappings"]
            assets["face_mappings"] = (
                [copy.copy(face_mapping) for face_mapping in face_mappings]
                if face_mappings
                else copy.copy(face_mappings)
            )

        file_client = AsyncFilesClient(base_client=self._base_client)

        # Upload image file if provided (required for all-faces mode)
        if "image_file_path" in assets and assets["image_file_path"]:
            image_file_path = assets["image_file_path"]
            assets["image_file_path"] = await file_client.upload_file(
                file=image_file_path
            )

        # Upload video file if video_source is "file" and video_file_path is provided
        if (
            assets.get("video_source") == "file"
            and "video_file_path" in assets
            and assets["video_file_path"]
        ):
            video_file_path = assets["video_file_path"]
            assets["video_file_path"] = await file_client.upload_file(
                file=video_file_path
            )

        # Upload face mappings if present
        if "face_mappings" in assets and assets["face_mappings"]:
            for face_mapping in assets["face_mappings"]:
                if "new_face" in face_mapping and face_mapping["new_face"]:
                    new_face_file_path = face_mapping["new_face"]
                    face_mapping["new_face"] = await file_client.upload_file(
                        file=new_face_file_path
                    )

        create_response = await self.create(
            assets=assets,
            end_seconds=end_seconds,
            start_seconds=start_seconds,
            height=height,
            name=name,
            style=style,
            width=width,
            resolution=resolution,
            request_options=request_options,
        )
        logger.info(f"Face Swap response: {create_response}")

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
        assets: params.V1FaceSwapCreateBodyAssets,
        end_seconds: float,
        start_seconds: float,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[typing_extensions.Literal["1080p", "480p", "4k", "720p"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        style: typing.Union[
            typing.Optional[params.V1FaceSwapCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1FaceSwapCreateResponse:
        """
        Face Swap Video

        Replace facial identity in an existing video while retaining the source body, clothing, scene and performance. Supply assets.video_source, the matching video_file_path or youtube_url, and start_seconds/end_seconds. Use a replacement image for all-faces mode, or detected-face mappings for individual-faces mode. For whole-character recasting or motion transfer to a reference character, use Character Replace instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for face selection, version and plan constraints. Review identity, occlusions, temporal stability and whether other people remain unchanged.

        POST /v1/face-swap

        Args:
            height: `height` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            name: Give your video a custom name for easy identification.
            resolution: Defaults to 480p. 720p and higher require a paid plan, a qualifying credit pack purchase or a successful Auto Reload. Each started second is billed at the selected resolution. The source video limits output resolution.
            style: Style of the face swap video.
            width: `width` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            assets: Provide the assets for face swap. For video, The `video_source` field determines whether `video_file_path` or `youtube_url` field is used
            end_seconds: End time of your clip (seconds). Must be greater than start_seconds and no later than the end of the video.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.face_swap.create(
            assets={
                "face_swap_mode": "all-faces",
                "image_file_path": "api-assets/id/1234.png",
                "video_file_path": "api-assets/id/1234.mp4",
                "video_source": "file",
            },
            end_seconds=5.0,
            start_seconds=0.0,
            name="My Face Swap video",
            resolution="480p",
            style={"version": "default"},
        )
        ```
        """
        _json = to_encodable(
            item={
                "height": height,
                "name": name,
                "resolution": resolution,
                "style": style,
                "width": width,
                "assets": assets,
                "end_seconds": end_seconds,
                "start_seconds": start_seconds,
            },
            dump_with=params._SerializerV1FaceSwapCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/face-swap",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1FaceSwapCreateResponse,
            request_options=request_options or default_request_options(),
        )
