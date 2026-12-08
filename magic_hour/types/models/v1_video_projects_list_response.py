import pydantic
import typing

from .v1_video_projects_list_response_items_item import (
    V1VideoProjectsListResponseItemsItem,
)


class V1VideoProjectsListResponse(pydantic.BaseModel):
    """
    V1VideoProjectsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    items: typing.List[V1VideoProjectsListResponseItemsItem] = pydantic.Field(
        alias="items",
    )
    next_cursor: typing.Optional[str] = pydantic.Field(
        alias="next_cursor",
    )
    """
    Cursor for the next page, or null when there are no more videos.
    """
