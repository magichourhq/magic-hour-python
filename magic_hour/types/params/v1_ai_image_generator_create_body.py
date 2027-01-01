import pydantic
import typing
import typing_extensions

from .v1_ai_image_generator_create_body_style import (
    V1AiImageGeneratorCreateBodyStyle,
    _SerializerV1AiImageGeneratorCreateBodyStyle,
)


class V1AiImageGeneratorCreateBody(typing_extensions.TypedDict):
    """
    V1AiImageGeneratorCreateBody
    """

    aspect_ratio: typing_extensions.NotRequired[
        typing_extensions.Literal["16:9", "1:1", "9:16"]
    ]
    """
    The aspect ratio of the output image(s). If not specified, defaults to `1:1` (square).
    """

    image_count: typing_extensions.Required[int]
    """
    Number of images to generate. Maximum varies by model.
    """

    model: typing_extensions.NotRequired[
        typing_extensions.Literal[
            "default",
            "flux-2-klein",
            "flux-3-klein",
            "flux-schnell",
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
            "qwen-image-2.1",
            "seedream",
            "seedream-v4",
            "seedream-v4.5",
            "seedream-v5-flash",
            "seedream-v5-pro",
            "z-image-turbo",
        ]
    ]
    """
    The AI model to use for image generation. Each model has different capabilities and costs.
    
    **Models:**
    - `default` - Use the model we recommend, which will change over time. This is recommended unless you need a specific model. This is the default behavior.
    - `flux-2-klein` - from 5 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: free, creator, pro, business
      - Image count allowed: 1
    - `flux-3-klein` - from 5 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: free, creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `flux-schnell` - from 5 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: free, creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `gpt-image-2` - from 50 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `gpt-image-2.5-flare` - from 100 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `gpt-image-2.6-sunburst` - from 100 credits/image
      - Supported resolutions: 1k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `krea-2` - from 10 credits/image
      - Supported resolutions: 640px, 1k
      - Available for tiers: free, creator, pro, business
      - Image count allowed: 1
    - `mai-image-2.7` - from 75 credits/image
      - Supported resolutions: 1k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `mai-image-2.7-flash` - from 25 credits/image
      - Supported resolutions: 1k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `nano-banana` - from 50 credits/image
      - Supported resolutions: 640px, 1k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `nano-banana-2` - from 100 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 4, 9, 16
    - `nano-banana-2-lite` - from 50 credits/image
      - Supported resolutions: 640px, 1k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `nano-banana-2.1` - from 50 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 4, 9, 16
    - `nano-banana-3` - from 50 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 4, 9, 16
    - `nano-banana-pro` - from 150 credits/image
      - Supported resolutions: 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 4, 9, 16
    - `qwen-image-2.1` - from 10 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: free, creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `seedream-v4` - from 40 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `seedream-v4.5` - from 50 credits/image
      - Supported resolutions: 640px, 1k, 2k, 4k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `seedream-v5-flash` - from 30 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `seedream-v5-pro` - from 75 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    - `z-image-turbo` - from 5 credits/image
      - Supported resolutions: 640px, 1k, 2k
      - Available for tiers: free, creator, pro, business
      - Image count allowed: 1, 2, 3, 4
    
    **Deprecated Enum Values:**
    - `seedream` - Use `seedream-v4` instead.
    
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your image a custom name for easy identification.
    """

    orientation: typing_extensions.NotRequired[
        typing_extensions.Literal["landscape", "portrait", "square"]
    ]
    """
    DEPRECATED: Use `aspect_ratio` instead. 
              
    The orientation of the output image(s). `aspect_ratio` takes precedence when `orientation` if both are provided.
    """

    resolution: typing_extensions.NotRequired[
        typing_extensions.Literal["1k", "2k", "4k", "640px", "auto"]
    ]
    """
    Maximum resolution (longest edge) for the output image.
    
    **Options:**
    - `640px` — up to 640px
    - `1k` — up to 1024px
    - `2k` — up to 2048px
    - `4k` — up to 4096px
    - `auto` — **Deprecated.** Mapped server-side from your subscription tier to the best matching resolution the model supports
    
    **Per-model support:**
    - `flux-2-klein` - 640px, 1k, 2k
    - `flux-3-klein` - 640px, 1k, 2k
    - `flux-schnell` - 640px, 1k, 2k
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
    - `qwen-image-2.1` - 640px, 1k, 2k
    - `seedream-v4` - 640px, 1k, 2k, 4k
    - `seedream-v4.5` - 640px, 1k, 2k, 4k
    - `seedream-v5-flash` - 640px, 1k, 2k
    - `seedream-v5-pro` - 640px, 1k, 2k
    - `z-image-turbo` - 640px, 1k, 2k
    
    Note: Resolution availability depends on the model and your subscription tier.
    """

    style: typing_extensions.Required[V1AiImageGeneratorCreateBodyStyle]
    """
    The art style to use for image generation.
    """


class _SerializerV1AiImageGeneratorCreateBody(pydantic.BaseModel):
    """
    Serializer for V1AiImageGeneratorCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    aspect_ratio: typing.Optional[typing_extensions.Literal["16:9", "1:1", "9:16"]] = (
        pydantic.Field(alias="aspect_ratio", default=None)
    )
    image_count: int = pydantic.Field(
        alias="image_count",
    )
    model: typing.Optional[
        typing_extensions.Literal[
            "default",
            "flux-2-klein",
            "flux-3-klein",
            "flux-schnell",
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
            "qwen-image-2.1",
            "seedream",
            "seedream-v4",
            "seedream-v4.5",
            "seedream-v5-flash",
            "seedream-v5-pro",
            "z-image-turbo",
        ]
    ] = pydantic.Field(alias="model", default=None)
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    orientation: typing.Optional[
        typing_extensions.Literal["landscape", "portrait", "square"]
    ] = pydantic.Field(alias="orientation", default=None)
    resolution: typing.Optional[
        typing_extensions.Literal["1k", "2k", "4k", "640px", "auto"]
    ] = pydantic.Field(alias="resolution", default=None)
    style: _SerializerV1AiImageGeneratorCreateBodyStyle = pydantic.Field(
        alias="style",
    )
