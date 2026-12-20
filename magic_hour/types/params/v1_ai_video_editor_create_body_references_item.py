import pydantic
import typing_extensions


class V1AiVideoEditorCreateBodyReferencesItem(typing_extensions.TypedDict):
    """
    V1AiVideoEditorCreateBodyReferencesItem
    """

    file_path: typing_extensions.Required[str]
    """
    Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """

    name: typing_extensions.Required[str]


class _SerializerV1AiVideoEditorCreateBodyReferencesItem(pydantic.BaseModel):
    """
    Serializer for V1AiVideoEditorCreateBodyReferencesItem handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    file_path: str = pydantic.Field(
        alias="file_path",
    )
    name: str = pydantic.Field(
        alias="name",
    )
