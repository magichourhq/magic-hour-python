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


class ImageToVideoClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1ImageToVideoGenerateBodyAssets,
        end_seconds: float,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "happywan",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
                    "kling-4.5-preview",
                    "ltx-2",
                    "ltx-2.3",
                    "ltx-2.5",
                    "minimax-h3",
                    "seedance",
                    "seedance-1.5",
                    "seedance-2.0",
                    "seedance-2.0-fast",
                    "seedance-2.0-mini",
                    "seedance-2.5",
                    "sora-2",
                    "veo3.1",
                    "veo3.1-audio",
                    "veo3.1-lite",
                    "wan-2.2",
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
        style: typing.Union[
            typing.Optional[params.V1ImageToVideoCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate image-to-video (alias for create with additional functionality).

        Create a Image To Video video. The estimated frame cost is calculated using 30 FPS. This amount is deducted from your account balance when a video is queued. Once the video is complete, the cost will be updated based on the actual number of frames rendered.

        Args:
            height: `height` is deprecated and no longer influences the output video's resolution.
            name: The name of video. This value is mainly used for your own identification of the video.
            resolution: Controls the output video resolution. Defaults to `720p` if not specified.
            style: Attributed used to dictate the style of the output
            width: `width` is deprecated and no longer influences the output video's resolution.
            assets: Provide the assets for image-to-video.
            end_seconds: The total duration of the output video in seconds.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Image-to-Video API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.image_to_video.generate(
            assets={"image_file_path": "path/to/image.png"},
            end_seconds=5.0,
            resolution="480p",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        file_client = FilesClient(base_client=self._base_client)

        # Upload image file
        image_file_path = assets["image_file_path"]
        assets["image_file_path"] = file_client.upload_file(file=image_file_path)

        end_image_file_path = assets.get("end_image_file_path")
        if end_image_file_path:
            assets["end_image_file_path"] = file_client.upload_file(
                file=end_image_file_path
            )

        create_response = self.create(
            assets=assets,
            end_seconds=end_seconds,
            height=height,
            model=model,
            name=name,
            resolution=resolution,
            style=style,
            width=width,
            audio=audio,
            request_options=request_options,
        )
        logger.info(f"Image-to-Video response: {create_response}")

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
        assets: params.V1ImageToVideoCreateBodyAssets,
        end_seconds: float,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "happywan",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
                    "kling-4.5-preview",
                    "ltx-2",
                    "ltx-2.3",
                    "ltx-2.5",
                    "minimax-h3",
                    "seedance",
                    "seedance-1.5",
                    "seedance-2.0",
                    "seedance-2.0-fast",
                    "seedance-2.0-mini",
                    "seedance-2.5",
                    "sora-2",
                    "veo3.1",
                    "veo3.1-audio",
                    "veo3.1-lite",
                    "wan-2.2",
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
        style: typing.Union[
            typing.Optional[params.V1ImageToVideoCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1ImageToVideoCreateResponse:
        """
        Image-to-Video

        Animate a starting image. Set `assets.image_file_path` to a direct image file URL or the `file_path` from [Generate Upload URLs](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls). Set `end_seconds` for the clip length and use `style.prompt` to guide the motion. For models that support an end frame, set `assets.end_image_file_path` to the final image.

        Sign in to [run a sample in the API Playground](https://magichour.ai/developer?tab=playground&tool=image-to-video&ref=docs-api-reference-playground&utm_source=docs&utm_medium=referral&utm_campaign=api-reference) without an API key. Running the sample uses credits.

        Use the returned `id` to [check the project](https://docs.magichour.ai/api-reference/video-projects/get-video-details) until its status is `complete`, then get the result from `downloads`.

        Credits are charged when the job is queued (`credits_charged` in the response). Failed jobs are refunded.

        ### Plan a 60-second landscape clip

        Start with a 16:9 image and set `model` to `ltx-2.5`, `end_seconds` to `60`, and `resolution` to `1080p`. One job uses 4320 credits and requires Creator-level access.

        The 1080p setting delivers a 1920 × 1080 video for a 16:9 source. LTX-2.5 generates at a lower resolution and upscales during export, so this setting cannot meet a native 1080p requirement.

        See [Image-to-Video](https://magichour.ai/products/image-to-video) for examples.

        POST /v1/image-to-video

        Args:
            audio: Set to `true` to generate sound. For current model names, audio defaults to `false` even if `style.prompt` includes dialogue.

        Audio support varies by model:
        * **`gemini-omni-1.2`**: Toggle-able: no additional credits for audio
        * **`happywan`**: Toggle-able: no additional credits for audio
        * **`kling-2.6`**: Not supported
        * **`kling-3.0`**: Toggle-able: audio adds extra credits when enabled
        * **`kling-4.0`**: Toggle-able: no additional credits for audio
        * **`kling-4.5-preview`**: Toggle-able: no additional credits for audio
        * **`ltx-2.5`**: Toggle-able: no additional credits for audio
        * **`minimax-h3`**: Toggle-able: no additional credits for audio
        * **`seedance-1.5`**: Toggle-able: audio adds extra credits when enabled
        * **`seedance-2.0`**: Toggle-able: no additional credits for audio
        * **`seedance-2.0-fast`**: Toggle-able: no additional credits for audio
        * **`seedance-2.0-mini`**: Toggle-able: no additional credits for audio
        * **`seedance-2.5`**: Toggle-able: no additional credits for audio
        * **`veo3.1`**: Toggle-able: audio adds extra credits when enabled
        * **`veo3.1-lite`**: Toggle-able: audio adds extra credits when enabled
        * **`wan-2.2`**: Not supported
        * **`wan-3.0`**: Toggle-able: no additional credits for audio

            height: `height` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            model: The AI model to use for video generation.

        * `default`: selects a model based on your account's model access, resolution, and duration. A qualifying credit pack purchase or a successful Auto Reload gives a Free account Creator-level model access.
        * `gemini-omni-1.2`: Best for precise clips up to 15s, references, and high-resolution output.
        * `happywan`: Clips up to 45 seconds with native audio and end-frame control.
        * `kling-2.6`: Best for action, motion blur, and controlled camera moves.
        * `kling-3.0`: Best for cinematic stories, references, and optional audio.
        * `kling-4.0`: Create cinematic videos with image and video references and optional audio.
        * `kling-4.5-preview`: Create videos up to 45 seconds with native dialogue, music, and sound effects.
        * `ltx-2.5`: Fastest for general scenes, long clips, audio, and rapid iteration.
        * `minimax-h3`: Great for reference-driven clips with native audio and longer durations.
        * `seedance-1.5`: Best for smooth, consistent motion with an end frame.
        * `seedance-2.0`: Best for reference-led clips with precise subject control.
        * `seedance-2.0-fast`: Fast reference-led clips with consistent motion and audio.
        * `seedance-2.0-mini`: Faster reference-led clips with consistent motion and audio.
        * `seedance-2.5`: Best for premium realism, detail, and natural motion.
        * `veo3.1`: Best for romantic interactions and expressive action, with realistic detail.
        * `veo3.1-lite`: Balanced realism and audio at a lower cost than Veo 3.1.
        * `wan-2.2`: Best for physical motion, action, and camera movement.
        * `wan-3.0`: High-quality video with native audio, long clips, and end-frame control.

        The legacy value `sora-2` runs `minimax-h3` and uses that model's limits and credit rates.

        If you specify the deprecated model value that includes the `-audio` suffix, this will be the same as included `audio` as `true`.
            name: Give your video a custom name for easy identification.
            resolution: If you omit the resolution and legacy quality settings, the API uses `720p` for models that support it and the lowest supported resolution for other models. On Free before a qualifying credit pack purchase or successful Auto Reload, the API uses `480p` instead. Estimates and `insufficient_credits` responses include the priced `model` and `resolution`. Send both in the create request to keep that price after buying credits.

        * **`gemini-omni-1.2`**: Supports 360p, 720p, 1080p, 4k.
        * **`happywan`**: Supports 480p, 720p, 1080p.
        * **`kling-2.6`**: Supports 720p, 1080p.
        * **`kling-3.0`**: Supports 720p, 1080p, 4k.
        * **`kling-4.0`**: Supports 720p, 1080p.
        * **`kling-4.5-preview`**: Supports 480p, 1080p.
        * **`ltx-2.5`**: Supports 480p, 720p, 1080p.
        * **`minimax-h3`**: Supports 480p, 720p, 1080p.
        * **`seedance-1.5`**: Supports 480p, 720p, 1080p.
        * **`seedance-2.0`**: Supports 480p, 720p, 1080p, 4k.
        * **`seedance-2.0-fast`**: Supports 480p, 720p.
        * **`seedance-2.0-mini`**: Supports 480p, 720p.
        * **`seedance-2.5`**: Supports 480p, 720p, 1080p, 4k.
        * **`veo3.1`**: Supports 720p, 1080p.
        * **`veo3.1-lite`**: Supports 720p, 1080p.
        * **`wan-2.2`**: Supports 480p, 720p, 1080p.
        * **`wan-3.0`**: Supports 480p, 720p, 1080p.

            style: Attributed used to dictate the style of the output
            width: `width` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            assets: Provide the assets for image-to-video.
            end_seconds: Output duration in seconds. On Free, choose up to 10 seconds unless you've bought a qualifying credit pack or completed an Auto Reload. The selected model must also support the duration.

        * **`gemini-omni-1.2`**: any integer from 3 to 15
        * **`happywan`**: any integer from 2 to 45
        * **`kling-2.6`**: 5, 10
        * **`kling-3.0`**: any integer from 3 to 15
        * **`kling-4.0`**: any integer from 3 to 30
        * **`kling-4.5-preview`**: any integer from 3 to 45
        * **`ltx-2.5`**: any integer from 1 to 60
        * **`minimax-h3`**: any integer from 1 to 30
        * **`seedance-1.5`**: any integer from 4 to 12
        * **`seedance-2.0`**: any integer from 4 to 15
        * **`seedance-2.0-fast`**: any integer from 4 to 15
        * **`seedance-2.0-mini`**: any integer from 4 to 15
        * **`seedance-2.5`**: any integer from 4 to 30
        * **`veo3.1`**: 4, 6, 8, 16, 24, 32, 40, 48, 56
        * **`veo3.1-lite`**: 4, 6, 8, 16, 24, 32, 40, 48, 56
        * **`wan-2.2`**: 3, 4, 5, 6, 7, 8, 9, 10, 15
        * **`wan-3.0`**: any integer from 2 to 30

            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.image_to_video.create(
            assets={
                "end_image_file_path": "api-assets/id/1234.png",
                "image_file_path": "api-assets/id/1234.png",
            },
            end_seconds=5.0,
            audio=True,
            model="ltx-2.5",
            name="My Image to Video video",
            resolution="480p",
        )
        ```
        """
        _json = to_encodable(
            item={
                "audio": audio,
                "height": height,
                "model": model,
                "name": name,
                "resolution": resolution,
                "style": style,
                "width": width,
                "assets": assets,
                "end_seconds": end_seconds,
            },
            dump_with=params._SerializerV1ImageToVideoCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/image-to-video",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1ImageToVideoCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncImageToVideoClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1ImageToVideoGenerateBodyAssets,
        end_seconds: float,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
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
        style: typing.Union[
            typing.Optional[params.V1ImageToVideoCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "happywan",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
                    "kling-4.5-preview",
                    "ltx-2",
                    "ltx-2.3",
                    "ltx-2.5",
                    "minimax-h3",
                    "seedance",
                    "seedance-1.5",
                    "seedance-2.0",
                    "seedance-2.0-fast",
                    "seedance-2.0-mini",
                    "seedance-2.5",
                    "sora-2",
                    "veo3.1",
                    "veo3.1-audio",
                    "veo3.1-lite",
                    "wan-2.2",
                    "wan-3.0",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate image-to-video (alias for create with additional functionality).

        Create a Image To Video video. The estimated frame cost is calculated using 30 FPS. This amount is deducted from your account balance when a video is queued. Once the video is complete, the cost will be updated based on the actual number of frames rendered.

        Args:
            height: `height` is deprecated and no longer influences the output video's resolution.
            name: The name of video. This value is mainly used for your own identification of the video.
            resolution: Controls the output video resolution. Defaults to `720p` if not specified.
            style: Attributed used to dictate the style of the output
            width: `width` is deprecated and no longer influences the output video's resolution.
            assets: Provide the assets for image-to-video.
            end_seconds: The total duration of the output video in seconds.
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Image-to-Video API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.image_to_video.generate(
            assets={"image_file_path": "path/to/image.png"},
            end_seconds=5.0,
            resolution="480p",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        file_client = AsyncFilesClient(base_client=self._base_client)

        # Upload image file
        image_file_path = assets["image_file_path"]
        assets["image_file_path"] = await file_client.upload_file(file=image_file_path)

        end_image_file_path = assets.get("end_image_file_path")
        if end_image_file_path:
            assets["end_image_file_path"] = await file_client.upload_file(
                file=end_image_file_path
            )

        create_response = await self.create(
            assets=assets,
            end_seconds=end_seconds,
            height=height,
            name=name,
            resolution=resolution,
            style=style,
            width=width,
            model=model,
            audio=audio,
            request_options=request_options,
        )
        logger.info(f"Image-to-Video response: {create_response}")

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
        assets: params.V1ImageToVideoCreateBodyAssets,
        end_seconds: float,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        height: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "happywan",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
                    "kling-4.5-preview",
                    "ltx-2",
                    "ltx-2.3",
                    "ltx-2.5",
                    "minimax-h3",
                    "seedance",
                    "seedance-1.5",
                    "seedance-2.0",
                    "seedance-2.0-fast",
                    "seedance-2.0-mini",
                    "seedance-2.5",
                    "sora-2",
                    "veo3.1",
                    "veo3.1-audio",
                    "veo3.1-lite",
                    "wan-2.2",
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
        style: typing.Union[
            typing.Optional[params.V1ImageToVideoCreateBodyStyle], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        width: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1ImageToVideoCreateResponse:
        """
        Image-to-Video

        Animate a starting image. Set `assets.image_file_path` to a direct image file URL or the `file_path` from [Generate Upload URLs](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls). Set `end_seconds` for the clip length and use `style.prompt` to guide the motion. For models that support an end frame, set `assets.end_image_file_path` to the final image.

        Sign in to [run a sample in the API Playground](https://magichour.ai/developer?tab=playground&tool=image-to-video&ref=docs-api-reference-playground&utm_source=docs&utm_medium=referral&utm_campaign=api-reference) without an API key. Running the sample uses credits.

        Use the returned `id` to [check the project](https://docs.magichour.ai/api-reference/video-projects/get-video-details) until its status is `complete`, then get the result from `downloads`.

        Credits are charged when the job is queued (`credits_charged` in the response). Failed jobs are refunded.

        ### Plan a 60-second landscape clip

        Start with a 16:9 image and set `model` to `ltx-2.5`, `end_seconds` to `60`, and `resolution` to `1080p`. One job uses 4320 credits and requires Creator-level access.

        The 1080p setting delivers a 1920 × 1080 video for a 16:9 source. LTX-2.5 generates at a lower resolution and upscales during export, so this setting cannot meet a native 1080p requirement.

        See [Image-to-Video](https://magichour.ai/products/image-to-video) for examples.

        POST /v1/image-to-video

        Args:
            audio: Set to `true` to generate sound. For current model names, audio defaults to `false` even if `style.prompt` includes dialogue.

        Audio support varies by model:
        * **`gemini-omni-1.2`**: Toggle-able: no additional credits for audio
        * **`happywan`**: Toggle-able: no additional credits for audio
        * **`kling-2.6`**: Not supported
        * **`kling-3.0`**: Toggle-able: audio adds extra credits when enabled
        * **`kling-4.0`**: Toggle-able: no additional credits for audio
        * **`kling-4.5-preview`**: Toggle-able: no additional credits for audio
        * **`ltx-2.5`**: Toggle-able: no additional credits for audio
        * **`minimax-h3`**: Toggle-able: no additional credits for audio
        * **`seedance-1.5`**: Toggle-able: audio adds extra credits when enabled
        * **`seedance-2.0`**: Toggle-able: no additional credits for audio
        * **`seedance-2.0-fast`**: Toggle-able: no additional credits for audio
        * **`seedance-2.0-mini`**: Toggle-able: no additional credits for audio
        * **`seedance-2.5`**: Toggle-able: no additional credits for audio
        * **`veo3.1`**: Toggle-able: audio adds extra credits when enabled
        * **`veo3.1-lite`**: Toggle-able: audio adds extra credits when enabled
        * **`wan-2.2`**: Not supported
        * **`wan-3.0`**: Toggle-able: no additional credits for audio

            height: `height` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            model: The AI model to use for video generation.

        * `default`: selects a model based on your account's model access, resolution, and duration. A qualifying credit pack purchase or a successful Auto Reload gives a Free account Creator-level model access.
        * `gemini-omni-1.2`: Best for precise clips up to 15s, references, and high-resolution output.
        * `happywan`: Clips up to 45 seconds with native audio and end-frame control.
        * `kling-2.6`: Best for action, motion blur, and controlled camera moves.
        * `kling-3.0`: Best for cinematic stories, references, and optional audio.
        * `kling-4.0`: Create cinematic videos with image and video references and optional audio.
        * `kling-4.5-preview`: Create videos up to 45 seconds with native dialogue, music, and sound effects.
        * `ltx-2.5`: Fastest for general scenes, long clips, audio, and rapid iteration.
        * `minimax-h3`: Great for reference-driven clips with native audio and longer durations.
        * `seedance-1.5`: Best for smooth, consistent motion with an end frame.
        * `seedance-2.0`: Best for reference-led clips with precise subject control.
        * `seedance-2.0-fast`: Fast reference-led clips with consistent motion and audio.
        * `seedance-2.0-mini`: Faster reference-led clips with consistent motion and audio.
        * `seedance-2.5`: Best for premium realism, detail, and natural motion.
        * `veo3.1`: Best for romantic interactions and expressive action, with realistic detail.
        * `veo3.1-lite`: Balanced realism and audio at a lower cost than Veo 3.1.
        * `wan-2.2`: Best for physical motion, action, and camera movement.
        * `wan-3.0`: High-quality video with native audio, long clips, and end-frame control.

        The legacy value `sora-2` runs `minimax-h3` and uses that model's limits and credit rates.

        If you specify the deprecated model value that includes the `-audio` suffix, this will be the same as included `audio` as `true`.
            name: Give your video a custom name for easy identification.
            resolution: If you omit the resolution and legacy quality settings, the API uses `720p` for models that support it and the lowest supported resolution for other models. On Free before a qualifying credit pack purchase or successful Auto Reload, the API uses `480p` instead. Estimates and `insufficient_credits` responses include the priced `model` and `resolution`. Send both in the create request to keep that price after buying credits.

        * **`gemini-omni-1.2`**: Supports 360p, 720p, 1080p, 4k.
        * **`happywan`**: Supports 480p, 720p, 1080p.
        * **`kling-2.6`**: Supports 720p, 1080p.
        * **`kling-3.0`**: Supports 720p, 1080p, 4k.
        * **`kling-4.0`**: Supports 720p, 1080p.
        * **`kling-4.5-preview`**: Supports 480p, 1080p.
        * **`ltx-2.5`**: Supports 480p, 720p, 1080p.
        * **`minimax-h3`**: Supports 480p, 720p, 1080p.
        * **`seedance-1.5`**: Supports 480p, 720p, 1080p.
        * **`seedance-2.0`**: Supports 480p, 720p, 1080p, 4k.
        * **`seedance-2.0-fast`**: Supports 480p, 720p.
        * **`seedance-2.0-mini`**: Supports 480p, 720p.
        * **`seedance-2.5`**: Supports 480p, 720p, 1080p, 4k.
        * **`veo3.1`**: Supports 720p, 1080p.
        * **`veo3.1-lite`**: Supports 720p, 1080p.
        * **`wan-2.2`**: Supports 480p, 720p, 1080p.
        * **`wan-3.0`**: Supports 480p, 720p, 1080p.

            style: Attributed used to dictate the style of the output
            width: `width` is deprecated and no longer influences the output video's resolution.

        This field is retained only for backward compatibility and will be removed in a future release.
            assets: Provide the assets for image-to-video.
            end_seconds: Output duration in seconds. On Free, choose up to 10 seconds unless you've bought a qualifying credit pack or completed an Auto Reload. The selected model must also support the duration.

        * **`gemini-omni-1.2`**: any integer from 3 to 15
        * **`happywan`**: any integer from 2 to 45
        * **`kling-2.6`**: 5, 10
        * **`kling-3.0`**: any integer from 3 to 15
        * **`kling-4.0`**: any integer from 3 to 30
        * **`kling-4.5-preview`**: any integer from 3 to 45
        * **`ltx-2.5`**: any integer from 1 to 60
        * **`minimax-h3`**: any integer from 1 to 30
        * **`seedance-1.5`**: any integer from 4 to 12
        * **`seedance-2.0`**: any integer from 4 to 15
        * **`seedance-2.0-fast`**: any integer from 4 to 15
        * **`seedance-2.0-mini`**: any integer from 4 to 15
        * **`seedance-2.5`**: any integer from 4 to 30
        * **`veo3.1`**: 4, 6, 8, 16, 24, 32, 40, 48, 56
        * **`veo3.1-lite`**: 4, 6, 8, 16, 24, 32, 40, 48, 56
        * **`wan-2.2`**: 3, 4, 5, 6, 7, 8, 9, 10, 15
        * **`wan-3.0`**: any integer from 2 to 30

            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.image_to_video.create(
            assets={
                "end_image_file_path": "api-assets/id/1234.png",
                "image_file_path": "api-assets/id/1234.png",
            },
            end_seconds=5.0,
            audio=True,
            model="ltx-2.5",
            name="My Image to Video video",
            resolution="480p",
        )
        ```
        """
        _json = to_encodable(
            item={
                "audio": audio,
                "height": height,
                "model": model,
                "name": name,
                "resolution": resolution,
                "style": style,
                "width": width,
                "assets": assets,
                "end_seconds": end_seconds,
            },
            dump_with=params._SerializerV1ImageToVideoCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/image-to-video",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1ImageToVideoCreateResponse,
            request_options=request_options or default_request_options(),
        )
