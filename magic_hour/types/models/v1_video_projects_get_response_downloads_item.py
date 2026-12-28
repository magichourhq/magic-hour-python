import pydantic


class V1VideoProjectsGetResponseDownloadsItem(pydantic.BaseModel):
    """
    The download URL and expiration date of the video project
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    expires_at: str = pydantic.Field(
        alias="expires_at",
    )
    url: str = pydantic.Field(
        alias="url",
    )
