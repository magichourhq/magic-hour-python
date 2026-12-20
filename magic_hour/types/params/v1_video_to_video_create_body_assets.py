import pydantic
import typing
import typing_extensions


class V1VideoToVideoCreateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the assets for video-to-video. For video, The `video_source` field determines whether `video_file_path` or `youtube_url` field is used
    """

    initial_image_path: typing_extensions.NotRequired[str]
    """
    Required for v3: an uploaded reference image path, or a completed image output owned by you. The caller supplies this image; the API does not generate it.
    """

    video_file_path: typing_extensions.NotRequired[str]
    """
    Your video file. Required if `video_source` is `file`. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """

    video_source: typing_extensions.Required[
        typing_extensions.Literal["file", "youtube"]
    ]
    """
    Choose your video source.
    """

    youtube_url: typing_extensions.NotRequired[str]
    """
    YouTube URL (required if `video_source` is `youtube`).
    """


class _SerializerV1VideoToVideoCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1VideoToVideoCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    initial_image_path: typing.Optional[str] = pydantic.Field(
        alias="initial_image_path", default=None
    )
    video_file_path: typing.Optional[str] = pydantic.Field(
        alias="video_file_path", default=None
    )
    video_source: typing_extensions.Literal["file", "youtube"] = pydantic.Field(
        alias="video_source",
    )
    youtube_url: typing.Optional[str] = pydantic.Field(
        alias="youtube_url", default=None
    )
