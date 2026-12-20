import pydantic
import typing
import typing_extensions

from .v1_head_swap_create_body_assets import (
    V1HeadSwapCreateBodyAssets,
    _SerializerV1HeadSwapCreateBodyAssets,
)


class V1HeadSwapCreateBody(typing_extensions.TypedDict):
    """
    V1HeadSwapCreateBody
    """

    assets: typing_extensions.Required[V1HeadSwapCreateBodyAssets]
    """
    Provide the body and head images for head swap
    """

    max_resolution: typing_extensions.NotRequired[int]
    """
    Deprecated: use `resolution`. Still accepted as a larger-dimension cap, limited by your plan (up to 2048px). Ignored when `resolution` is provided.
    """

    name: typing_extensions.NotRequired[str]
    """
    Give your image a custom name for easy identification.
    """

    resolution: typing_extensions.NotRequired[
        typing_extensions.Literal["1k", "2k", "640px"]
    ]
    """
    1k and 2k require a paid account. This setting overrides `max_resolution`.
    """


class _SerializerV1HeadSwapCreateBody(pydantic.BaseModel):
    """
    Serializer for V1HeadSwapCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    assets: _SerializerV1HeadSwapCreateBodyAssets = pydantic.Field(
        alias="assets",
    )
    max_resolution: typing.Optional[int] = pydantic.Field(
        alias="max_resolution", default=None
    )
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    resolution: typing.Optional[typing_extensions.Literal["1k", "2k", "640px"]] = (
        pydantic.Field(alias="resolution", default=None)
    )
