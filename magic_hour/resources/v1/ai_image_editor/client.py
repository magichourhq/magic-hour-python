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
from magic_hour.resources.v1.image_projects.client import (
    AsyncImageProjectsClient,
    ImageProjectsClient,
)
from magic_hour.types import models, params


logger = get_sdk_logger(__name__)


class AiImageEditorClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def generate(
        self,
        *,
        assets: params.V1AiImageEditorGenerateBodyAssets,
        style: params.V1AiImageEditorCreateBodyStyle,
        aspect_ratio: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "16:9", "1:1", "2:3", "3:2", "4:3", "4:5", "9:16", "auto"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        image_count: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "flux-2-klein",
                    "flux-3-klein",
                    "gpt-image-2",
                    "gpt-image-2.5-flare",
                    "gpt-image-2.6-sunburst",
                    "krea-2",
                    "mai-image-2.7",
                    "mai-image-2.7-flash",
                    "nano-banana",
                    "nano-banana-2",
                    "nano-banana-2-lite",
                    "nano-banana-2.1",
                    "nano-banana-3",
                    "nano-banana-pro",
                    "qwen-edit",
                    "qwen-image-2.1",
                    "seedream-v4",
                    "seedream-v4.5",
                    "seedream-v5-flash",
                    "seedream-v5-pro",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1k", "2k", "4k", "640px", "auto"]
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
        Generate edited image (alias for create with additional functionality).

        Edit image using AI. Each edit costs 5 credits.

        Args:
            name: The name of image. This value is mainly used for your own identification of the image.
            assets: Provide the assets for image editor
            style: Image editing parameters
            wait_for_completion: Whether to wait for the image project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1ImageProjectsGetResponseWithDownloads: The response from the AI Image Editor API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = client.v1.ai_image_editor.generate(
            assets={"image_file_paths": ["path/to/image.png", "path/to/image2.png"]},
            style={"prompt": "Add a sunset background"},
            name="Edited Image",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        if "image_file_paths" in assets:
            assets["image_file_paths"] = copy.copy(assets["image_file_paths"])

        file_client = FilesClient(base_client=self._base_client)

        if "image_file_path" in assets:
            image_file_path = assets["image_file_path"]
            assets["image_file_path"] = file_client.upload_file(file=image_file_path)

        if "image_file_paths" in assets:
            uploaded_images = [
                file_client.upload_file(file=image_file_path)
                for image_file_path in assets["image_file_paths"]
            ]
            if uploaded_images:
                assets["image_file_paths"] = uploaded_images

        create_response = self.create(
            assets=assets,
            style=style,
            aspect_ratio=aspect_ratio,
            image_count=image_count,
            model=model,
            name=name,
            resolution=resolution,
            request_options=request_options,
        )
        logger.info(f"AI Image Editor response: {create_response}")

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
        assets: params.V1AiImageEditorCreateBodyAssets,
        style: params.V1AiImageEditorCreateBodyStyle,
        aspect_ratio: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "16:9", "1:1", "2:3", "3:2", "4:3", "4:5", "9:16", "auto"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        image_count: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "flux-2-klein",
                    "flux-3-klein",
                    "gpt-image-2",
                    "gpt-image-2.5-flare",
                    "gpt-image-2.6-sunburst",
                    "krea-2",
                    "mai-image-2.7",
                    "mai-image-2.7-flash",
                    "nano-banana",
                    "nano-banana-2",
                    "nano-banana-2-lite",
                    "nano-banana-2.1",
                    "nano-banana-3",
                    "nano-banana-pro",
                    "qwen-edit",
                    "qwen-image-2.1",
                    "seedream-v4",
                    "seedream-v4.5",
                    "seedream-v5-flash",
                    "seedream-v5-pro",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1k", "2k", "4k", "640px", "auto"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1AiImageEditorCreateResponse:
        """
        AI Image Editor

        Edit images with AI.

        Sign in to [run a sample in the API Playground](https://magichour.ai/developer?tab=playground&tool=ai-image-editor&ref=docs-api-reference-playground&utm_source=docs&utm_medium=referral&utm_campaign=api-reference) without an API key. Running the sample uses credits.

        POST /v1/ai-image-editor

        Args:
            aspect_ratio: The aspect ratio of the output image(s). If not specified, defaults to `auto`. Ignored for `flux-2-klein`, `krea-2`, `mai-image-2.7`, and `mai-image-2.7-flash` when an input image is provided; the output keeps the source image's aspect ratio.
            image_count: Number of images to generate. Maximum varies by model. Defaults to 1 if not specified.
            model: The AI model to use for image editing. Each model has different capabilities and costs.

        **Models:**
        - `default` - Use the model we recommend, which will change over time. This is recommended unless you need a specific model. This is the default behavior. Paid requests with more than 3 input images or a saved item use `nano-banana`.
        - `flux-2-klein` - from 5 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 5
        - `flux-3-klein` - from 5 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 1
        - `gpt-image-2` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `gpt-image-2.5-flare` - from 100 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `gpt-image-2.6-sunburst` - from 100 credits/image
          - Supported resolutions: 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 4
        - `krea-2` - from 10 credits/image
          - Supported resolutions: 640px, 1k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 1
        - `mai-image-2.7` - from 75 credits/image
          - Supported resolutions: 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 4
        - `mai-image-2.7-flash` - from 25 credits/image
          - Supported resolutions: 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 4
        - `nano-banana` - from 50 credits/image
          - Supported resolutions: 640px, 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-2` - from 100 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-2-lite` - from 50 credits/image
          - Supported resolutions: 640px, 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-2.1` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-3` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-pro` - from 150 credits/image
          - Supported resolutions: 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `qwen-edit` - from 10 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 2
        - `qwen-image-2.1` - from 10 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 2
        - `seedream-v4` - from 40 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `seedream-v4.5` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `seedream-v5-flash` - from 30 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `seedream-v5-pro` - from 75 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9

            name: Give your image a custom name for easy identification.
            resolution: Maximum resolution (longest edge) for the output image.

        **Options:**
        - `640px` — up to 640px
        - `1k` — up to 1024px
        - `2k` — up to 2048px
        - `4k` — up to 4096px
        - `auto` — **Deprecated.** Mapped server-side from your subscription tier to the best matching resolution the model supports

        **Per-model support:**
        - `flux-2-klein` - 640px, 1k, 2k
        - `flux-3-klein` - 640px, 1k, 2k
        - `gpt-image-2` - 640px, 1k, 2k, 4k
        - `gpt-image-2.5-flare` - 640px, 1k, 2k, 4k
        - `gpt-image-2.6-sunburst` - 1k
        - `krea-2` - 640px, 1k
        - `mai-image-2.7` - 1k
        - `mai-image-2.7-flash` - 1k
        - `nano-banana` - 640px, 1k
        - `nano-banana-2` - 640px, 1k, 2k, 4k
        - `nano-banana-2-lite` - 640px, 1k
        - `nano-banana-2.1` - 640px, 1k, 2k, 4k
        - `nano-banana-3` - 640px, 1k, 2k, 4k
        - `nano-banana-pro` - 1k, 2k, 4k
        - `qwen-edit` - 640px, 1k, 2k
        - `qwen-image-2.1` - 640px, 1k, 2k
        - `seedream-v4` - 640px, 1k, 2k, 4k
        - `seedream-v4.5` - 640px, 1k, 2k, 4k
        - `seedream-v5-flash` - 640px, 1k, 2k
        - `seedream-v5-pro` - 640px, 1k, 2k

        Note: Resolution availability depends on the model and your subscription tier.
            assets: Provide the assets for image edit
            style: V1AiImageEditorCreateBodyStyle
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v1.ai_image_editor.create(
            assets={
                "image_file_paths": [
                    "api-assets/id/1234.png",
                    "saved-items/id/item-id/collage-3c1b71cc-4a48-44f9-9230-a2870083ea12.jpg",
                ]
            },
            style={"prompt": "Give me sunglasses"},
            aspect_ratio="1:1",
            image_count=1.0,
            model="flux-2-klein",
            name="My AI Image Editor image",
            resolution="640px",
        )
        ```
        """
        _json = to_encodable(
            item={
                "aspect_ratio": aspect_ratio,
                "image_count": image_count,
                "model": model,
                "name": name,
                "resolution": resolution,
                "assets": assets,
                "style": style,
            },
            dump_with=params._SerializerV1AiImageEditorCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/ai-image-editor",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1AiImageEditorCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncAiImageEditorClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def generate(
        self,
        *,
        assets: params.V1AiImageEditorGenerateBodyAssets,
        style: params.V1AiImageEditorCreateBodyStyle,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        aspect_ratio: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "16:9", "1:1", "2:3", "3:2", "4:3", "4:5", "9:16", "auto"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        image_count: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "flux-2-klein",
                    "flux-3-klein",
                    "gpt-image-2",
                    "gpt-image-2.5-flare",
                    "gpt-image-2.6-sunburst",
                    "krea-2",
                    "mai-image-2.7",
                    "mai-image-2.7-flash",
                    "nano-banana",
                    "nano-banana-2",
                    "nano-banana-2-lite",
                    "nano-banana-2.1",
                    "nano-banana-3",
                    "nano-banana-pro",
                    "qwen-edit",
                    "qwen-image-2.1",
                    "seedream-v4",
                    "seedream-v4.5",
                    "seedream-v5-flash",
                    "seedream-v5-pro",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1k", "2k", "4k", "640px", "auto"]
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
        Generate edited image (alias for create with additional functionality).

        Edit image using AI. Each edit costs 5 credits.

        Args:
            name: The name of image. This value is mainly used for your own identification of the image.
            assets: Provide the assets for image editor
            style: Image editing parameters
            wait_for_completion: Whether to wait for the image project to complete
            download_outputs: Whether to download the outputs
            download_directory: The directory to download the outputs to. If not provided, the outputs will be downloaded to the current working directory
            max_wait_seconds: Maximum seconds to keep polling. When it elapses, the latest response is returned as is
            request_options: Additional options to customize the HTTP request

        Returns:
            V1ImageProjectsGetResponseWithDownloads: The response from the AI Image Editor API with the downloaded paths if `download_outputs` is True.

        Examples:
        ```py
        response = await client.v1.ai_image_editor.generate(
            assets={"image_file_paths": ["path/to/image.png", "path/to/image2.png"]},
            style={"prompt": "Add a sunset background"},
            name="Edited Image",
            wait_for_completion=True,
            download_outputs=True,
            download_directory=".",
        )
        ```
        """

        assets = copy.copy(assets)
        if "image_file_paths" in assets:
            assets["image_file_paths"] = copy.copy(assets["image_file_paths"])

        file_client = AsyncFilesClient(base_client=self._base_client)

        if "image_file_path" in assets:
            image_file_path = assets["image_file_path"]
            assets["image_file_path"] = await file_client.upload_file(
                file=image_file_path
            )

        if "image_file_paths" in assets:
            uploaded_images = [
                await file_client.upload_file(file=image_file_path)
                for image_file_path in assets["image_file_paths"]
            ]
            if uploaded_images:
                assets["image_file_paths"] = uploaded_images

        create_response = await self.create(
            assets=assets,
            style=style,
            name=name,
            aspect_ratio=aspect_ratio,
            image_count=image_count,
            model=model,
            resolution=resolution,
            request_options=request_options,
        )
        logger.info(f"AI Image Editor response: {create_response}")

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
        assets: params.V1AiImageEditorCreateBodyAssets,
        style: params.V1AiImageEditorCreateBodyStyle,
        aspect_ratio: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "16:9", "1:1", "2:3", "3:2", "4:3", "4:5", "9:16", "auto"
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        image_count: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "default",
                    "flux-2-klein",
                    "flux-3-klein",
                    "gpt-image-2",
                    "gpt-image-2.5-flare",
                    "gpt-image-2.6-sunburst",
                    "krea-2",
                    "mai-image-2.7",
                    "mai-image-2.7-flash",
                    "nano-banana",
                    "nano-banana-2",
                    "nano-banana-2-lite",
                    "nano-banana-2.1",
                    "nano-banana-3",
                    "nano-banana-pro",
                    "qwen-edit",
                    "qwen-image-2.1",
                    "seedream-v4",
                    "seedream-v4.5",
                    "seedream-v5-flash",
                    "seedream-v5-pro",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        resolution: typing.Union[
            typing.Optional[
                typing_extensions.Literal["1k", "2k", "4k", "640px", "auto"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1AiImageEditorCreateResponse:
        """
        AI Image Editor

        Edit images with AI.

        Sign in to [run a sample in the API Playground](https://magichour.ai/developer?tab=playground&tool=ai-image-editor&ref=docs-api-reference-playground&utm_source=docs&utm_medium=referral&utm_campaign=api-reference) without an API key. Running the sample uses credits.

        POST /v1/ai-image-editor

        Args:
            aspect_ratio: The aspect ratio of the output image(s). If not specified, defaults to `auto`. Ignored for `flux-2-klein`, `krea-2`, `mai-image-2.7`, and `mai-image-2.7-flash` when an input image is provided; the output keeps the source image's aspect ratio.
            image_count: Number of images to generate. Maximum varies by model. Defaults to 1 if not specified.
            model: The AI model to use for image editing. Each model has different capabilities and costs.

        **Models:**
        - `default` - Use the model we recommend, which will change over time. This is recommended unless you need a specific model. This is the default behavior. Paid requests with more than 3 input images or a saved item use `nano-banana`.
        - `flux-2-klein` - from 5 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 5
        - `flux-3-klein` - from 5 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 1
        - `gpt-image-2` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `gpt-image-2.5-flare` - from 100 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `gpt-image-2.6-sunburst` - from 100 credits/image
          - Supported resolutions: 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 4
        - `krea-2` - from 10 credits/image
          - Supported resolutions: 640px, 1k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 1
        - `mai-image-2.7` - from 75 credits/image
          - Supported resolutions: 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 4
        - `mai-image-2.7-flash` - from 25 credits/image
          - Supported resolutions: 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 4
        - `nano-banana` - from 50 credits/image
          - Supported resolutions: 640px, 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-2` - from 100 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-2-lite` - from 50 credits/image
          - Supported resolutions: 640px, 1k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-2.1` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-3` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `nano-banana-pro` - from 150 credits/image
          - Supported resolutions: 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `qwen-edit` - from 10 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 2
        - `qwen-image-2.1` - from 10 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: free, creator, pro, business
          - Max additional input images: 2
        - `seedream-v4` - from 40 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `seedream-v4.5` - from 50 credits/image
          - Supported resolutions: 640px, 1k, 2k, 4k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `seedream-v5-flash` - from 30 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9
        - `seedream-v5-pro` - from 75 credits/image
          - Supported resolutions: 640px, 1k, 2k
          - Available for tiers: creator, pro, business
          - Max additional input images: 9

            name: Give your image a custom name for easy identification.
            resolution: Maximum resolution (longest edge) for the output image.

        **Options:**
        - `640px` — up to 640px
        - `1k` — up to 1024px
        - `2k` — up to 2048px
        - `4k` — up to 4096px
        - `auto` — **Deprecated.** Mapped server-side from your subscription tier to the best matching resolution the model supports

        **Per-model support:**
        - `flux-2-klein` - 640px, 1k, 2k
        - `flux-3-klein` - 640px, 1k, 2k
        - `gpt-image-2` - 640px, 1k, 2k, 4k
        - `gpt-image-2.5-flare` - 640px, 1k, 2k, 4k
        - `gpt-image-2.6-sunburst` - 1k
        - `krea-2` - 640px, 1k
        - `mai-image-2.7` - 1k
        - `mai-image-2.7-flash` - 1k
        - `nano-banana` - 640px, 1k
        - `nano-banana-2` - 640px, 1k, 2k, 4k
        - `nano-banana-2-lite` - 640px, 1k
        - `nano-banana-2.1` - 640px, 1k, 2k, 4k
        - `nano-banana-3` - 640px, 1k, 2k, 4k
        - `nano-banana-pro` - 1k, 2k, 4k
        - `qwen-edit` - 640px, 1k, 2k
        - `qwen-image-2.1` - 640px, 1k, 2k
        - `seedream-v4` - 640px, 1k, 2k, 4k
        - `seedream-v4.5` - 640px, 1k, 2k, 4k
        - `seedream-v5-flash` - 640px, 1k, 2k
        - `seedream-v5-pro` - 640px, 1k, 2k

        Note: Resolution availability depends on the model and your subscription tier.
            assets: Provide the assets for image edit
            style: V1AiImageEditorCreateBodyStyle
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v1.ai_image_editor.create(
            assets={
                "image_file_paths": [
                    "api-assets/id/1234.png",
                    "saved-items/id/item-id/collage-3c1b71cc-4a48-44f9-9230-a2870083ea12.jpg",
                ]
            },
            style={"prompt": "Give me sunglasses"},
            aspect_ratio="1:1",
            image_count=1.0,
            model="flux-2-klein",
            name="My AI Image Editor image",
            resolution="640px",
        )
        ```
        """
        _json = to_encodable(
            item={
                "aspect_ratio": aspect_ratio,
                "image_count": image_count,
                "model": model,
                "name": name,
                "resolution": resolution,
                "assets": assets,
                "style": style,
            },
            dump_with=params._SerializerV1AiImageEditorCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/ai-image-editor",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1AiImageEditorCreateResponse,
            request_options=request_options or default_request_options(),
        )
