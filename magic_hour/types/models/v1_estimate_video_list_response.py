import pydantic
import typing


class V1EstimateVideoListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    estimated_credits: int = pydantic.Field(
        alias="estimated_credits",
    )
    """
    Credits a create request with these fields charges.
    """
    model: typing.Optional[str] = pydantic.Field(alias="model", default=None)
    """
    Model used for `estimated_credits`. Only returned for `image-to-video` and `text-to-video`.
    """
    resolution: typing.Optional[str] = pydantic.Field(alias="resolution", default=None)
    """
    Resolution used for `estimated_credits`. Only returned for `image-to-video` and `text-to-video`.
    """
