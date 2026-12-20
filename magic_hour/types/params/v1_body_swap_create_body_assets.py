import pydantic
import typing_extensions


class V1BodySwapCreateBodyAssets(typing_extensions.TypedDict):
    """
    Person image and scene image for body swap
    """

    person_file_path: typing_extensions.Required[str]
    """
    Image of the person to place into the scene. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """

    scene_file_path: typing_extensions.Required[str]
    """
    Original scene image (background). Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """


class _SerializerV1BodySwapCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1BodySwapCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    person_file_path: str = pydantic.Field(
        alias="person_file_path",
    )
    scene_file_path: str = pydantic.Field(
        alias="scene_file_path",
    )
