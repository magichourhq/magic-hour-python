import pydantic
import typing_extensions


class V1HeadSwapCreateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the body and head images for head swap
    """

    body_file_path: typing_extensions.Required[str]
    """
    Image that receives the swapped head. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """

    head_file_path: typing_extensions.Required[str]
    """
    Image of the head to place on the body. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """


class _SerializerV1HeadSwapCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1HeadSwapCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    body_file_path: str = pydantic.Field(
        alias="body_file_path",
    )
    head_file_path: str = pydantic.Field(
        alias="head_file_path",
    )
