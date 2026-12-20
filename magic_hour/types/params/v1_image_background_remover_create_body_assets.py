import pydantic
import typing
import typing_extensions


class V1ImageBackgroundRemoverCreateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the assets for background removal
    """

    background_image_file_path: typing_extensions.NotRequired[str]
    """
    The image used as the new background for the image_file_path. This image will be resized to match the image in image_file_path. Please make sure the resolution between the images are similar.
    
    Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """

    image_file_path: typing_extensions.Required[str]
    """
    The image to remove the background. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """


class _SerializerV1ImageBackgroundRemoverCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1ImageBackgroundRemoverCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    background_image_file_path: typing.Optional[str] = pydantic.Field(
        alias="background_image_file_path", default=None
    )
    image_file_path: str = pydantic.Field(
        alias="image_file_path",
    )
