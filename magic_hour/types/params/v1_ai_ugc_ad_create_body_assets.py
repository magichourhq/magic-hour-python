import pydantic
import typing
import typing_extensions


class V1AiUgcAdCreateBodyAssets(typing_extensions.TypedDict, total=False):
    """
    V1AiUgcAdCreateBodyAssets
    """

    image_file_path: typing_extensions.Required[str]
    """
    Prepared image to animate. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """


class _SerializerV1AiUgcAdCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1AiUgcAdCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    image_file_path: str = pydantic.Field(
        alias="image_file_path",
    )
