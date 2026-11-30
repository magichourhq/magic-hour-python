import typing
import typing_extensions

from magic_hour.helpers.logger import get_sdk_logger
from magic_hour.helpers.polling import validate_max_wait_seconds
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


class TextToVideoClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        end_seconds: float,
        style: params.V1TextToVideoCreateBodyStyle,
        aspect_ratio: typing.Union[
            typing.Optional[typing_extensions.Literal["16:9", "1:1", "9:16"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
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
        orientation: typing.Union[
            typing.Optional[
                typing_extensions.Literal["landscape", "portrait", "square"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[typing.List[params.V1TextToVideoCreateBodyReferencesItem]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate text-to-video (alias for create with additional functionality).

        Create a Text To Video video. The estimated frame cost is calculated using 30 FPS. This amount is deducted from your account balance when a video is queued. Once the video is complete, the cost will be updated based on the actual number of frames rendered.

        Args:
            name: The name of video. This value is mainly used for your own identification of the video.
            resolution: Controls the output video resolution. Defaults to `720p` if not specified.
            end_seconds: The total duration of the output video in seconds.
            orientation: Determines the orientation of the output video
            style: V1TextToVideoCreateBodyStyle
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on polling when `wait_for_completion` is True. Raises VideoProjectPollingTimeoutError when it runs out; the project keeps running and can be resumed with `client.v1.video_projects.check_result`.
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Text-to-Video API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.text_to_video.generate(
            end_seconds=5.0,
            orientation="landscape",
            style={"prompt": "a dog running through a meadow"},
            resolution="480p",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """
        validate_max_wait_seconds(max_wait_seconds)

        create_response = self.create(
            end_seconds=end_seconds,
            orientation=orientation,
            style=style,
            name=name,
            resolution=resolution,
            model=model,
            aspect_ratio=aspect_ratio,
            audio=audio,
            references=references,
            request_options=request_options,
        )
        logger.info(f"Text-to-Video response: {create_response}")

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
        end_seconds: float,
        style: params.V1TextToVideoCreateBodyStyle,
        aspect_ratio: typing.Union[
            typing.Optional[typing_extensions.Literal["16:9", "1:1", "9:16"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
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
        orientation: typing.Union[
            typing.Optional[
                typing_extensions.Literal["landscape", "portrait", "square"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[typing.List[params.V1TextToVideoCreateBodyReferencesItem]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1TextToVideoCreateResponse:
        """
        Text-to-Video

        **What this API does**

        Create the same Text To Video you can make in the browser, but programmatically, so you can automate it, run it at scale, or connect it to your own app or workflow.

        **Good for**
        - Automation and batch processing
        - Adding text to video into apps, pipelines, or tools

        **How it works (3 steps)**
        1) Upload your inputs (video, image, or audio) with [Generate Upload URLs](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls) and copy the `file_path`.
        2) Send a request to create a text to video job with the basic fields.
        3) Check the job status until it's `complete`, then download the result from `downloads`.

        **Key options**
        - Inputs: usually a file, sometimes a YouTube link, depending on project type
        - Resolution: output size and plan requirements vary by workflow and model. Some workflows derive output size from the input video.
        - Extra fields: e.g. `face_swap_mode`, `start_seconds`/`end_seconds`, or a text prompt

        **Cost**
        Credits are charged when the job is queued (`credits_charged` in the response). Tools billed per frame charge an estimate and settle to the frames that actually render once the job finishes; tools billed per second charge the final amount upfront. Failed jobs are refunded.

        For detailed examples, see the [product page](https://magichour.ai/products/text-to-video).

        POST /v1/text-to-video

        Args:
            aspect_ratio: Determines the aspect ratio of the output video.

        * **`gemini-omni-1.2`**: Supports 16:9, 9:16.
        * **`kling-2.6`**: Supports 9:16, 16:9, 1:1.
        * **`kling-3.0`**: Supports 9:16, 16:9, 1:1.
        * **`kling-4.0`**: Supports 9:16, 16:9, 1:1.
        * **`ltx-2.5`**: Supports 9:16, 16:9, 1:1.
        * **`minimax-h3`**: Supports 16:9, 9:16, 1:1.
        * **`seedance-1.5`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.0`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.0-fast`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.0-mini`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.5`**: Supports 9:16, 16:9, 1:1.
        * **`veo3.1`**: Supports 9:16, 16:9.
        * **`veo3.1-lite`**: Supports 9:16, 16:9.
        * **`wan-2.2`**: Supports 9:16, 16:9, 1:1.
        * **`wan-3.0`**: Supports 16:9, 9:16, 1:1.

            audio: Whether to include audio in the video. Defaults to `false` if not specified.

        Audio support varies by model:
        * **`gemini-omni-1.2`**: Toggle-able: no additional credits for audio
        * **`kling-2.6`**: Not supported
        * **`kling-3.0`**: Toggle-able: audio adds extra credits when enabled
        * **`kling-4.0`**: Toggle-able: no additional credits for audio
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

            model: The AI model to use for video generation.

        * `default`: automatically selects a model based on subscription tier, resolution and duration.
        * `gemini-omni-1.2`: Best for precise clips up to 15s, references, and high-resolution output.
        * `kling-2.6`: Best for action, motion blur, and controlled camera moves.
        * `kling-3.0`: Best for cinematic stories, references, and optional audio.
        * `kling-4.0`: Create cinematic videos with image and video references and optional audio.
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
            orientation: Deprecated. Use `aspect_ratio` instead.
            references: Name references without @ and refer to them as @name in style.prompt. Names must be unique, ignoring case. Maximum 50 references total. Omit for no references.

        Reference media for video generation.

        Supported models and reference media:
        * **`gemini-omni-1.2`**: Supports images, videos. Up to 10 references.
        * **`kling-3.0`**: Supports images, videos. Up to 10 references.
        * **`kling-4.0`**: Supports images, videos. Up to 10 references.
        * **`minimax-h3`**: Supports images, videos, audio. Up to 10 references. Video references must be 2–15 seconds each and 15 seconds combined, and are used in full. Audio references must be 2–15 seconds each and are used in full.
        * **`seedance-2.0`**: Supports images, videos, audio. Up to 10 references.
        * **`seedance-2.0-fast`**: Supports images, videos, audio. Up to 10 references.
        * **`seedance-2.0-mini`**: Supports images, videos, audio. Up to 10 references.
        * **`seedance-2.5`**: Supports images, videos, audio. Up to 50 references. Maximum 30 images, 10 videos and 10 audio references. The worker trims video references to 30 seconds combined and audio references to 30 seconds combined. Audio references require an image or video reference.
        * **`veo3.1`**: Supports images. Up to 3 references. Requires `end_seconds` of 8.
        * **`wan-3.0`**: Supports images, videos, audio. Up to 10 references.
            resolution: Controls the output video resolution. With no resolution or legacy quality override, Free requests use `480p` when `model` is omitted or set to `default`. Other requests default to `720p`.
        When you choose a specific model on Free, pass `480p` explicitly for a model that supports it.

        * **`gemini-omni-1.2`**: Supports 360p, 720p, 1080p, 4k.
        * **`kling-2.6`**: Supports 720p, 1080p.
        * **`kling-3.0`**: Supports 720p, 1080p, 4k.
        * **`kling-4.0`**: Supports 720p, 1080p.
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

            end_seconds: The total duration of the output video in seconds. Supported durations depend on the chosen model:

        * **`gemini-omni-1.2`**: any integer from 3 to 15
        * **`kling-2.6`**: 5, 10
        * **`kling-3.0`**: any integer from 3 to 15
        * **`kling-4.0`**: any integer from 3 to 30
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

            style: V1TextToVideoCreateBodyStyle
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.text_to_video.create(
            end_seconds=5.0,
            style={"prompt": "a dog running"},
            aspect_ratio="16:9",
            audio=True,
            model="ltx-2.5",
            name="My Text To Video video",
            resolution="480p",
        )
        ```
        """
        _json = to_encodable(
            item={
                "aspect_ratio": aspect_ratio,
                "audio": audio,
                "model": model,
                "name": name,
                "orientation": orientation,
                "references": references,
                "resolution": resolution,
                "end_seconds": end_seconds,
                "style": style,
            },
            dump_with=params._SerializerV1TextToVideoCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/text-to-video",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1TextToVideoCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncTextToVideoClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        end_seconds: float,
        orientation: typing.Union[
            typing.Optional[
                typing_extensions.Literal["landscape", "portrait", "square"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        style: params.V1TextToVideoCreateBodyStyle,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        aspect_ratio: typing.Union[
            typing.Optional[typing_extensions.Literal["16:9", "1:1", "9:16"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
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
        references: typing.Union[
            typing.Optional[typing.List[params.V1TextToVideoCreateBodyReferencesItem]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        wait_for_completion: bool = True,
        download_outputs: bool = True,
        download_directory: typing.Optional[str] = None,
        max_wait_seconds: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ):
        """
        Generate text-to-video (alias for create with additional functionality).

        Create a Text To Video video. The estimated frame cost is calculated using 30 FPS. This amount is deducted from your account balance when a video is queued. Once the video is complete, the cost will be updated based on the actual number of frames rendered.

        Args:
            name: The name of video. This value is mainly used for your own identification of the video.
            resolution: Controls the output video resolution. Defaults to `720p` if not specified.
            end_seconds: The total duration of the output video in seconds.
            orientation: Determines the orientation of the output video
            style: V1TextToVideoCreateBodyStyle
            wait_for_completion: Whether to wait for the video project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Optional upper bound, in seconds, on polling when `wait_for_completion` is True. Raises VideoProjectPollingTimeoutError when it runs out; the project keeps running and can be resumed with `client.v1.video_projects.check_result`.
            request_options: Additional options to customize the HTTP request

        Returns:
            V1VideoProjectsGetResponseWithDownloads: The response from the Text-to-Video API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.text_to_video.generate(
            end_seconds=5.0,
            orientation="landscape",
            style={"prompt": "a dog running through a meadow"},
            resolution="480p",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """
        validate_max_wait_seconds(max_wait_seconds)

        create_response = await self.create(
            end_seconds=end_seconds,
            orientation=orientation,
            style=style,
            name=name,
            resolution=resolution,
            aspect_ratio=aspect_ratio,
            model=model,
            audio=audio,
            references=references,
            request_options=request_options,
        )
        logger.info(f"Text-to-Video response: {create_response}")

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
        end_seconds: float,
        style: params.V1TextToVideoCreateBodyStyle,
        aspect_ratio: typing.Union[
            typing.Optional[typing_extensions.Literal["16:9", "1:1", "9:16"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        audio: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "gemini-omni-1.1",
                    "gemini-omni-1.2",
                    "kling-1.6",
                    "kling-2.5",
                    "kling-2.5-audio",
                    "kling-2.6",
                    "kling-3.0",
                    "kling-4.0",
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
        orientation: typing.Union[
            typing.Optional[
                typing_extensions.Literal["landscape", "portrait", "square"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        references: typing.Union[
            typing.Optional[typing.List[params.V1TextToVideoCreateBodyReferencesItem]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1TextToVideoCreateResponse:
        """
        Text-to-Video

        **What this API does**

        Create the same Text To Video you can make in the browser, but programmatically, so you can automate it, run it at scale, or connect it to your own app or workflow.

        **Good for**
        - Automation and batch processing
        - Adding text to video into apps, pipelines, or tools

        **How it works (3 steps)**
        1) Upload your inputs (video, image, or audio) with [Generate Upload URLs](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls) and copy the `file_path`.
        2) Send a request to create a text to video job with the basic fields.
        3) Check the job status until it's `complete`, then download the result from `downloads`.

        **Key options**
        - Inputs: usually a file, sometimes a YouTube link, depending on project type
        - Resolution: output size and plan requirements vary by workflow and model. Some workflows derive output size from the input video.
        - Extra fields: e.g. `face_swap_mode`, `start_seconds`/`end_seconds`, or a text prompt

        **Cost**
        Credits are charged when the job is queued (`credits_charged` in the response). Tools billed per frame charge an estimate and settle to the frames that actually render once the job finishes; tools billed per second charge the final amount upfront. Failed jobs are refunded.

        For detailed examples, see the [product page](https://magichour.ai/products/text-to-video).

        POST /v1/text-to-video

        Args:
            aspect_ratio: Determines the aspect ratio of the output video.

        * **`gemini-omni-1.2`**: Supports 16:9, 9:16.
        * **`kling-2.6`**: Supports 9:16, 16:9, 1:1.
        * **`kling-3.0`**: Supports 9:16, 16:9, 1:1.
        * **`kling-4.0`**: Supports 9:16, 16:9, 1:1.
        * **`ltx-2.5`**: Supports 9:16, 16:9, 1:1.
        * **`minimax-h3`**: Supports 16:9, 9:16, 1:1.
        * **`seedance-1.5`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.0`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.0-fast`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.0-mini`**: Supports 9:16, 16:9, 1:1.
        * **`seedance-2.5`**: Supports 9:16, 16:9, 1:1.
        * **`veo3.1`**: Supports 9:16, 16:9.
        * **`veo3.1-lite`**: Supports 9:16, 16:9.
        * **`wan-2.2`**: Supports 9:16, 16:9, 1:1.
        * **`wan-3.0`**: Supports 16:9, 9:16, 1:1.

            audio: Whether to include audio in the video. Defaults to `false` if not specified.

        Audio support varies by model:
        * **`gemini-omni-1.2`**: Toggle-able: no additional credits for audio
        * **`kling-2.6`**: Not supported
        * **`kling-3.0`**: Toggle-able: audio adds extra credits when enabled
        * **`kling-4.0`**: Toggle-able: no additional credits for audio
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

            model: The AI model to use for video generation.

        * `default`: automatically selects a model based on subscription tier, resolution and duration.
        * `gemini-omni-1.2`: Best for precise clips up to 15s, references, and high-resolution output.
        * `kling-2.6`: Best for action, motion blur, and controlled camera moves.
        * `kling-3.0`: Best for cinematic stories, references, and optional audio.
        * `kling-4.0`: Create cinematic videos with image and video references and optional audio.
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
            orientation: Deprecated. Use `aspect_ratio` instead.
            references: Name references without @ and refer to them as @name in style.prompt. Names must be unique, ignoring case. Maximum 50 references total. Omit for no references.

        Reference media for video generation.

        Supported models and reference media:
        * **`gemini-omni-1.2`**: Supports images, videos. Up to 10 references.
        * **`kling-3.0`**: Supports images, videos. Up to 10 references.
        * **`kling-4.0`**: Supports images, videos. Up to 10 references.
        * **`minimax-h3`**: Supports images, videos, audio. Up to 10 references. Video references must be 2–15 seconds each and 15 seconds combined, and are used in full. Audio references must be 2–15 seconds each and are used in full.
        * **`seedance-2.0`**: Supports images, videos, audio. Up to 10 references.
        * **`seedance-2.0-fast`**: Supports images, videos, audio. Up to 10 references.
        * **`seedance-2.0-mini`**: Supports images, videos, audio. Up to 10 references.
        * **`seedance-2.5`**: Supports images, videos, audio. Up to 50 references. Maximum 30 images, 10 videos and 10 audio references. The worker trims video references to 30 seconds combined and audio references to 30 seconds combined. Audio references require an image or video reference.
        * **`veo3.1`**: Supports images. Up to 3 references. Requires `end_seconds` of 8.
        * **`wan-3.0`**: Supports images, videos, audio. Up to 10 references.
            resolution: Controls the output video resolution. With no resolution or legacy quality override, Free requests use `480p` when `model` is omitted or set to `default`. Other requests default to `720p`.
        When you choose a specific model on Free, pass `480p` explicitly for a model that supports it.

        * **`gemini-omni-1.2`**: Supports 360p, 720p, 1080p, 4k.
        * **`kling-2.6`**: Supports 720p, 1080p.
        * **`kling-3.0`**: Supports 720p, 1080p, 4k.
        * **`kling-4.0`**: Supports 720p, 1080p.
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

            end_seconds: The total duration of the output video in seconds. Supported durations depend on the chosen model:

        * **`gemini-omni-1.2`**: any integer from 3 to 15
        * **`kling-2.6`**: 5, 10
        * **`kling-3.0`**: any integer from 3 to 15
        * **`kling-4.0`**: any integer from 3 to 30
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

            style: V1TextToVideoCreateBodyStyle
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.text_to_video.create(
            end_seconds=5.0,
            style={"prompt": "a dog running"},
            aspect_ratio="16:9",
            audio=True,
            model="ltx-2.5",
            name="My Text To Video video",
            resolution="480p",
        )
        ```
        """
        _json = to_encodable(
            item={
                "aspect_ratio": aspect_ratio,
                "audio": audio,
                "model": model,
                "name": name,
                "orientation": orientation,
                "references": references,
                "resolution": resolution,
                "end_seconds": end_seconds,
                "style": style,
            },
            dump_with=params._SerializerV1TextToVideoCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/text-to-video",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1TextToVideoCreateResponse,
            request_options=request_options or default_request_options(),
        )
