import pydantic
import typing
import typing_extensions

from .v1_ai_qr_code_generator_create_body_style import (
    V1AiQrCodeGeneratorCreateBodyStyle,
    _SerializerV1AiQrCodeGeneratorCreateBodyStyle,
)


class V1AiQrCodeGeneratorCreateBody(typing_extensions.TypedDict):
    """
    V1AiQrCodeGeneratorCreateBody
    """

    content: typing_extensions.Required[str]
    """
    The content of the QR code, up to 1273 UTF-8 bytes.
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your image a custom name for easy identification.
    """

    style: typing_extensions.Required[V1AiQrCodeGeneratorCreateBodyStyle]


class _SerializerV1AiQrCodeGeneratorCreateBody(pydantic.BaseModel):
    """
    Serializer for V1AiQrCodeGeneratorCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    content: str = pydantic.Field(
        alias="content",
    )
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    style: _SerializerV1AiQrCodeGeneratorCreateBodyStyle = pydantic.Field(
        alias="style",
    )
