import pydantic
import typing
import typing_extensions

from .v1_face_swap_photo_create_body_assets import (
    V1FaceSwapPhotoCreateBodyAssets,
    _SerializerV1FaceSwapPhotoCreateBodyAssets,
)


class V1FaceSwapPhotoCreateBody(typing_extensions.TypedDict):
    """
    V1FaceSwapPhotoCreateBody
    """

    assets: typing_extensions.Required[V1FaceSwapPhotoCreateBodyAssets]
    """
    Provide the assets for face swap photo
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your image a custom name for easy identification.
    """

    resolution: typing_extensions.NotRequired[
        typing_extensions.Literal["1k", "2k", "4k", "640px"]
    ]
    """
    1k and higher require a paid account. Omit this field to keep the default resolution limit and flat rate.
    """


class _SerializerV1FaceSwapPhotoCreateBody(pydantic.BaseModel):
    """
    Serializer for V1FaceSwapPhotoCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    assets: _SerializerV1FaceSwapPhotoCreateBodyAssets = pydantic.Field(
        alias="assets",
    )
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    resolution: typing.Optional[
        typing_extensions.Literal["1k", "2k", "4k", "640px"]
    ] = pydantic.Field(alias="resolution", default=None)
