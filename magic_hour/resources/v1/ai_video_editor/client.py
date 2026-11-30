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


class AiVideoEditorClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1AiVideoEditorGenerateBodyAssets,
        end_seconds: float,
        style: params.V1AiVideoEditorCreateBodyStyle,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "gemini-omni",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-4.0",
                    "ltx-2.3",
                    "ltx-2.5",
                    "wan-3.0",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[
                typing.List[params.V1AiVideoEditorCreateBodyReferencesItem]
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
        Generate AI video editor video (alias for create with additional functionality).

        Create a Video Editor video. Credits are only charged for the frames that actually render.

        Args:
            name: Give your video a custom name for easy identification.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            assets: Provide the assets for video editing.
            end_seconds: End time of your clip in seconds. Must be greater than `start_seconds`. Duration must be between 3 and 10 seconds.
            style: V1AiVideoEditorCreateBodyStyle
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on polling when `wait_for_completion` is True. Raises VideoProjectPollingTimeoutError when it runs out; the project keeps running and can be resumed with `client.v1.video_projects.check_result`.
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the AI Video Editor API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.ai_video_editor.generate(
            assets={"video_file_path": "path/to/video.mp4"},
            end_seconds=5.0,
            style={"prompt": "Change the car color to blue"},
            name="My Video Editor video",
            start_seconds=0.0,
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """
        validate_max_wait_seconds(max_wait_seconds)

        file_client = FilesClient(base_client=self._base_client)

        video_file_path = assets["video_file_path"]
        assets["video_file_path"] = file_client.upload_file(file=video_file_path)

        create_response = self.create(
            assets=assets,
            end_seconds=end_seconds,
            style=style,
            model=model,
            name=name,
            resolution=resolution,
            start_seconds=start_seconds,
            references=references,
            request_options=request_options,
        )
        logger.info(f"AI Video Editor response: {create_response}")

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
        assets: params.V1AiVideoEditorCreateBodyAssets,
        end_seconds: float,
        style: params.V1AiVideoEditorCreateBodyStyle,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "gemini-omni",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-4.0",
                    "ltx-2.3",
                    "ltx-2.5",
                    "wan-3.0",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[
                typing.List[params.V1AiVideoEditorCreateBodyReferencesItem]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1AiVideoEditorCreateResponse:
        """
        AI Video Editor

        **What this API does**

        Create the same Video Editor you can make in the browser, but programmatically, so you can automate it, run it at scale, or connect it to your own app or workflow.

        **Good for**
        - Automation and batch processing
        - Adding video editor into apps, pipelines, or tools

        **How it works (3 steps)**
        1) Upload your inputs (video, image, or audio) with [Generate Upload URLs](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls) and copy the `file_path`.
        2) Send a request to create a video editor job with the basic fields.
        3) Check the job status until it's `complete`, then download the result from `downloads`.

        **Key options**
        - Inputs: usually a file, sometimes a YouTube link, depending on project type
        - Resolution: output size and plan requirements vary by workflow and model. Some workflows derive output size from the input video.
        - Extra fields: e.g. `face_swap_mode`, `start_seconds`/`end_seconds`, or a text prompt

        **Cost**
        Credits are charged when the job is queued (`credits_charged` in the response). Tools billed per frame charge an estimate and settle to the frames that actually render once the job finishes; tools billed per second charge the final amount upfront. Failed jobs are refunded.

        For detailed examples, see the [product page](https://magichour.ai/products/ai-video-editor).

        POST /v1/ai-video-editor

        Args:
            model: The AI model to use for video editing. Defaults to `ltx-2.5` on free tiers and `gemini-omni-1.2` on paid tiers.

        * `gemini-omni-1.2`: Best for precise clips up to 15s, references, and high-resolution output. Requires a paid tier.
        * `wan-3.0`: High-quality video with native audio, long clips, and end-frame control. Requires a paid tier.
        * `ltx-2.5`: Fastest for general scenes, long clips, audio, and rapid iteration.
        * `kling-4.0`: Create cinematic videos with image and video references and optional audio. Requires a paid tier.
            name: Give your video a custom name for easy identification.
            references: Name references without @ and refer to them as @name in style.prompt. Names must be unique, ignoring case. Maximum 10 references total. Omit for no references.

        Reference images for gemini-omni-1.2, wan-3.0, kling-4.0.
            resolution: Output resolution. Defaults to `480p` for free tier and `720p` for paid. Supported per model: `gemini-omni-1.2`: 360p, 720p, 1080p, 4k; `wan-3.0`: 480p, 720p, 1080p; `ltx-2.5`: 480p, 720p, 1080p; `kling-4.0`: 720p, 1080p.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            assets: Provide the assets for video editing.
            end_seconds: End time of your clip in seconds. Must be greater than `start_seconds`. Allowed duration depends on model: `gemini-omni-1.2`: 3-15s, `wan-3.0`: 2-15s, `ltx-2.5`: 0.5-60s (30s at 1080p), `kling-4.0`: 3-30s.
            style: V1AiVideoEditorCreateBodyStyle
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.ai_video_editor.create(
            assets={"video_file_path": "api-assets/id/1234.mp4"},
            end_seconds=5.0,
            style={"prompt": "Change the car color to blue"},
            model="ltx-2.5",
            name="My Video Editor video",
            resolution="480p",
            start_seconds=0.0,
        )
        ```
        """
        _json = to_encodable(
            item={
                "model": model,
                "name": name,
                "references": references,
                "resolution": resolution,
                "start_seconds": start_seconds,
                "assets": assets,
                "end_seconds": end_seconds,
                "style": style,
            },
            dump_with=params._SerializerV1AiVideoEditorCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/ai-video-editor",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1AiVideoEditorCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncAiVideoEditorClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1AiVideoEditorGenerateBodyAssets,
        end_seconds: float,
        style: params.V1AiVideoEditorCreateBodyStyle,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "gemini-omni",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-4.0",
                    "ltx-2.3",
                    "ltx-2.5",
                    "wan-3.0",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[
                typing.List[params.V1AiVideoEditorCreateBodyReferencesItem]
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
        Generate AI video editor video (alias for create with additional functionality).

        Create a Video Editor video. Credits are only charged for the frames that actually render.

        Args:
            name: Give your video a custom name for easy identification.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            assets: Provide the assets for video editing.
            end_seconds: End time of your clip in seconds. Must be greater than `start_seconds`. Duration must be between 3 and 10 seconds.
            style: V1AiVideoEditorCreateBodyStyle
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on polling when `wait_for_completion` is True. Raises VideoProjectPollingTimeoutError when it runs out; the project keeps running and can be resumed with `client.v1.video_projects.check_result`.
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the AI Video Editor API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.ai_video_editor.generate(
            assets={"video_file_path": "path/to/video.mp4"},
            end_seconds=5.0,
            style={"prompt": "Change the car color to blue"},
            name="My Video Editor video",
            start_seconds=0.0,
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """
        validate_max_wait_seconds(max_wait_seconds)

        file_client = AsyncFilesClient(base_client=self._base_client)

        video_file_path = assets["video_file_path"]
        assets["video_file_path"] = await file_client.upload_file(file=video_file_path)

        create_response = await self.create(
            assets=assets,
            end_seconds=end_seconds,
            style=style,
            model=model,
            name=name,
            resolution=resolution,
            start_seconds=start_seconds,
            references=references,
            request_options=request_options,
        )
        logger.info(f"AI Video Editor response: {create_response}")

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
        assets: params.V1AiVideoEditorCreateBodyAssets,
        end_seconds: float,
        style: params.V1AiVideoEditorCreateBodyStyle,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "gemini-omni",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-4.0",
                    "ltx-2.3",
                    "ltx-2.5",
                    "wan-3.0",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[
                typing.List[params.V1AiVideoEditorCreateBodyReferencesItem]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        start_seconds: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1AiVideoEditorCreateResponse:
        """
        AI Video Editor

        **What this API does**

        Create the same Video Editor you can make in the browser, but programmatically, so you can automate it, run it at scale, or connect it to your own app or workflow.

        **Good for**
        - Automation and batch processing
        - Adding video editor into apps, pipelines, or tools

        **How it works (3 steps)**
        1) Upload your inputs (video, image, or audio) with [Generate Upload URLs](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls) and copy the `file_path`.
        2) Send a request to create a video editor job with the basic fields.
        3) Check the job status until it's `complete`, then download the result from `downloads`.

        **Key options**
        - Inputs: usually a file, sometimes a YouTube link, depending on project type
        - Resolution: output size and plan requirements vary by workflow and model. Some workflows derive output size from the input video.
        - Extra fields: e.g. `face_swap_mode`, `start_seconds`/`end_seconds`, or a text prompt

        **Cost**
        Credits are charged when the job is queued (`credits_charged` in the response). Tools billed per frame charge an estimate and settle to the frames that actually render once the job finishes; tools billed per second charge the final amount upfront. Failed jobs are refunded.

        For detailed examples, see the [product page](https://magichour.ai/products/ai-video-editor).

        POST /v1/ai-video-editor

        Args:
            model: The AI model to use for video editing. Defaults to `ltx-2.5` on free tiers and `gemini-omni-1.2` on paid tiers.

        * `gemini-omni-1.2`: Best for precise clips up to 15s, references, and high-resolution output. Requires a paid tier.
        * `wan-3.0`: High-quality video with native audio, long clips, and end-frame control. Requires a paid tier.
        * `ltx-2.5`: Fastest for general scenes, long clips, audio, and rapid iteration.
        * `kling-4.0`: Create cinematic videos with image and video references and optional audio. Requires a paid tier.
            name: Give your video a custom name for easy identification.
            references: Name references without @ and refer to them as @name in style.prompt. Names must be unique, ignoring case. Maximum 10 references total. Omit for no references.

        Reference images for gemini-omni-1.2, wan-3.0, kling-4.0.
            resolution: Output resolution. Defaults to `480p` for free tier and `720p` for paid. Supported per model: `gemini-omni-1.2`: 360p, 720p, 1080p, 4k; `wan-3.0`: 480p, 720p, 1080p; `ltx-2.5`: 480p, 720p, 1080p; `kling-4.0`: 720p, 1080p.
            start_seconds: Start time of your clip (seconds). Must be ≥ 0.
            assets: Provide the assets for video editing.
            end_seconds: End time of your clip in seconds. Must be greater than `start_seconds`. Allowed duration depends on model: `gemini-omni-1.2`: 3-15s, `wan-3.0`: 2-15s, `ltx-2.5`: 0.5-60s (30s at 1080p), `kling-4.0`: 3-30s.
            style: V1AiVideoEditorCreateBodyStyle
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.ai_video_editor.create(
            assets={"video_file_path": "api-assets/id/1234.mp4"},
            end_seconds=5.0,
            style={"prompt": "Change the car color to blue"},
            model="ltx-2.5",
            name="My Video Editor video",
            resolution="480p",
            start_seconds=0.0,
        )
        ```
        """
        _json = to_encodable(
            item={
                "model": model,
                "name": name,
                "references": references,
                "resolution": resolution,
                "start_seconds": start_seconds,
                "assets": assets,
                "end_seconds": end_seconds,
                "style": style,
            },
            dump_with=params._SerializerV1AiVideoEditorCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/ai-video-editor",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1AiVideoEditorCreateResponse,
            request_options=request_options or default_request_options(),
        )
