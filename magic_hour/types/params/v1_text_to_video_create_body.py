import pydantic
import typing
import typing_extensions

from .v1_text_to_video_create_body_references_item import (
    V1TextToVideoCreateBodyReferencesItem,
    _SerializerV1TextToVideoCreateBodyReferencesItem,
)
from .v1_text_to_video_create_body_style import (
    V1TextToVideoCreateBodyStyle,
    _SerializerV1TextToVideoCreateBodyStyle,
)
from magic_hour.types import models


class V1TextToVideoCreateBody(typing_extensions.TypedDict):
    """
    V1TextToVideoCreateBody
    """

    aspect_ratio: typing_extensions.NotRequired[
        typing_extensions.Literal["16:9", "1:1", "9:16"]
    ]
    """
    Determines the aspect ratio of the output video.
    
    * **`gemini-omni-1.2`**: Supports 16:9, 9:16.
    * **`happywan`**: Supports 16:9, 9:16, 1:1.
    * **`kling-2.6`**: Supports 9:16, 16:9, 1:1.
    * **`kling-3.0`**: Supports 9:16, 16:9, 1:1.
    * **`kling-4.0`**: Supports 9:16, 16:9, 1:1.
    * **`kling-4.5-preview`**: Supports 9:16, 16:9, 1:1.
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
    
    """

    audio: typing_extensions.NotRequired[bool]
    """
    Set to `true` to generate sound. For current model names, audio defaults to `false` even if `style.prompt` includes dialogue.
    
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
    
    """

    end_seconds: typing_extensions.Required[float]
    """
    Output duration in seconds. On Free, choose up to 10 seconds unless you've bought a qualifying credit pack or completed an Auto Reload. The selected model must also support the duration.
    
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
    
    """

    model: typing_extensions.NotRequired[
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
    ]
    """
    The AI model to use for video generation.
    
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
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your video a custom name for easy identification.
    """

    orientation: typing_extensions.NotRequired[
        typing_extensions.Literal["landscape", "portrait", "square"]
    ]
    """
    Deprecated. Use `aspect_ratio` instead.
    """

    references: typing_extensions.NotRequired[
        typing.List[V1TextToVideoCreateBodyReferencesItem]
    ]
    """
    Name references without @ and refer to them as @name in style.prompt. Names must be unique, ignoring case. Maximum 50 references total. Omit for no references.
    
    Reference media for video generation. If you omit `model` or set it to `default`, the API selects a model that supports references.
    
    Supported models and reference media:
    * **`gemini-omni-1.2`**: Supports images, videos. Up to 10 references, including at most 3 videos.
    * **`happywan`**: Supports images, videos, audio. Up to 10 references, including at most 1 video. Audio references require an image or video reference.
    * **`kling-3.0`**: Supports images, videos. Up to 7 references, including at most 1 video. With a video reference, up to 4 images.
    * **`kling-4.0`**: Supports images, videos. Up to 10 references, including at most 1 video.
    * **`minimax-h3`**: Supports images, videos, audio. Up to 10 references, including at most 9 images, 3 videos, and 3 audio files. Audio references require an image or video reference. Video references must be 2–15 seconds each and 15 seconds combined, and are used in full. Audio references must be 2–15 seconds each and are used in full.
    * **`seedance-2.0`**: Supports images, videos, audio. Up to 10 references, including at most 3 videos and 3 audio files. Audio references require an image or video reference.
    * **`seedance-2.0-fast`**: Supports images, videos, audio. Up to 10 references, including at most 3 videos and 3 audio files. Audio references require an image or video reference.
    * **`seedance-2.0-mini`**: Supports images, videos, audio. Up to 10 references, including at most 3 videos and 3 audio files. Audio references require an image or video reference.
    * **`seedance-2.5`**: Supports images, videos, audio. Up to 50 references, including at most 30 images, 10 videos, and 10 audio files. Audio references require an image or video reference. The worker trims video references to 30 seconds combined and audio references to 30 seconds combined.
    * **`veo3.1`**: Supports images. Up to 3 references. Requires `end_seconds` of 8.
    * **`wan-3.0`**: Supports images, videos, audio. Up to 10 references, including at most 5 videos and 5 audio files. Audio references require an image or video reference.
    """

    resolution: typing_extensions.NotRequired[
        typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
    ]
    """
    If you omit the resolution and legacy quality settings, the API uses `720p` for models that support it and the lowest supported resolution for other models. On Free before a qualifying credit pack purchase or successful Auto Reload, the API uses `480p` instead. Estimates and `insufficient_credits` responses include the priced `model` and `resolution`. Send both in the create request to keep that price after buying credits.
    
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
    
    """

    style: typing_extensions.Required[V1TextToVideoCreateBodyStyle]


class _SerializerV1TextToVideoCreateBody(pydantic.BaseModel):
    """
    Serializer for V1TextToVideoCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    aspect_ratio: typing.Optional[typing_extensions.Literal["16:9", "1:1", "9:16"]] = (
        pydantic.Field(alias="aspect_ratio", default=None)
    )
    audio: typing.Optional[bool] = pydantic.Field(alias="audio", default=None)
    end_seconds: float = pydantic.Field(
        alias="end_seconds",
    )
    model: typing.Optional[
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
    ] = pydantic.Field(alias="model", default=None)
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    orientation: typing.Optional[
        typing_extensions.Literal["landscape", "portrait", "square"]
    ] = pydantic.Field(alias="orientation", default=None)
    references: typing.Optional[
        typing.List[_SerializerV1TextToVideoCreateBodyReferencesItem]
    ] = pydantic.Field(alias="references", default=None)
    resolution: typing.Optional[
        typing_extensions.Literal["1080p", "360p", "480p", "4k", "720p"]
    ] = pydantic.Field(alias="resolution", default=None)
    style: _SerializerV1TextToVideoCreateBodyStyle = pydantic.Field(
        alias="style",
    )
