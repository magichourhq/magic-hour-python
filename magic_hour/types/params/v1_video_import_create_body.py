import pydantic
import typing
import typing_extensions

from .v1_video_import_create_body_assets import (
    V1VideoImportCreateBodyAssets,
    _SerializerV1VideoImportCreateBodyAssets,
)


class V1VideoImportCreateBody(typing_extensions.TypedDict):
    """
    V1VideoImportCreateBody
    """

    assets: typing_extensions.Required[V1VideoImportCreateBodyAssets]

    end_seconds: typing_extensions.Required[float]
    """
    End time of your clip (seconds). Must be greater than start_seconds.
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your video a custom name for easy identification.
    """


class _SerializerV1VideoImportCreateBody(pydantic.BaseModel):
    """
    Serializer for V1VideoImportCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    assets: _SerializerV1VideoImportCreateBodyAssets = pydantic.Field(
        alias="assets",
    )
    end_seconds: float = pydantic.Field(
        alias="end_seconds",
    )
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
