import pydantic
import typing_extensions


class V1AiVoiceClonerCreateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the assets for voice cloning.
    """

    audio_file_path: typing_extensions.Required[str]
    """
    The audio used to clone the voice. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """


class _SerializerV1AiVoiceClonerCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1AiVoiceClonerCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    audio_file_path: str = pydantic.Field(
        alias="audio_file_path",
    )
