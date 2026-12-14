import pydantic
import typing_extensions


class V1VideoImportCreateBodyAssets(typing_extensions.TypedDict):
    """
    V1VideoImportCreateBodyAssets
    """

    image_file_path: typing_extensions.Required[str]
    """
    Poster image shown for the video. The file_path returned by the upload urls API.
    """

    video_file_path: typing_extensions.Required[str]
    """
    Video to import. The file_path returned by the upload urls API.
    """


class _SerializerV1VideoImportCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1VideoImportCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    image_file_path: str = pydantic.Field(
        alias="image_file_path",
    )
    video_file_path: str = pydantic.Field(
        alias="video_file_path",
    )
