import pydantic
import typing
import typing_extensions

from .v1_ai_image_upscaler_create_body_assets import (
    V1AiImageUpscalerCreateBodyAssets,
    _SerializerV1AiImageUpscalerCreateBodyAssets,
)
from .v1_ai_image_upscaler_create_body_style import (
    V1AiImageUpscalerCreateBodyStyle,
    _SerializerV1AiImageUpscalerCreateBodyStyle,
)


class V1AiImageUpscalerCreateBody(typing_extensions.TypedDict):
    """
    V1AiImageUpscalerCreateBody
    """

    assets: typing_extensions.Required[V1AiImageUpscalerCreateBodyAssets]
    """
    Provide the assets for upscaling
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your image a custom name for easy identification.
    """

    scale_factor: typing_extensions.Required[float]
    """
    Set the scale factor to 2 or 4. On Free, use 2 unless you've bought a qualifying credit pack or completed an Auto Reload. Either purchase unlocks 4x upscaling. Creator, Pro, and Business support both scale factors.
    """

    style: typing_extensions.NotRequired[V1AiImageUpscalerCreateBodyStyle]
    """
    Style settings for the upscale. Use `mode` (`"preserve"`, `"balanced"`, or `"creative"`). Defaults to `"balanced"`.
    """


class _SerializerV1AiImageUpscalerCreateBody(pydantic.BaseModel):
    """
    Serializer for V1AiImageUpscalerCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    assets: _SerializerV1AiImageUpscalerCreateBodyAssets = pydantic.Field(
        alias="assets",
    )
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    scale_factor: float = pydantic.Field(
        alias="scale_factor",
    )
    style: typing.Optional[_SerializerV1AiImageUpscalerCreateBodyStyle] = (
        pydantic.Field(alias="style", default=None)
    )
