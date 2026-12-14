import pydantic
import typing
import typing_extensions


class V1AiImageEditorCreateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the assets for image edit
    """

    image_file_path: typing_extensions.NotRequired[str]
    """
    Deprecated: Please use `image_file_paths` instead as edits with multiple images are now supported. The image used in the edit. This value is either
    - a direct URL to the file. The URL path must end in a supported file extension.
    - `file_path` field from the response of the [upload urls API](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls).
    
    See the [file upload guide](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls#input-file) for details.
    
    """

    image_file_paths: typing_extensions.NotRequired[typing.List[str]]
    """
    Up to 10 images, including up to 5 saved references depending on the model. From `GET /v1/saved-items`, use `file_path` for a collage or a single image. Mention a single image by @name to use it as a reference. Otherwise it stays a plain photo. This value is either
    - a direct URL to the file. The URL path must end in a supported file extension.
    - `file_path` field from the response of the [upload urls API](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls).
    
    See the [file upload guide](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls#input-file) for details.
    
    """


class _SerializerV1AiImageEditorCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1AiImageEditorCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    image_file_path: typing.Optional[str] = pydantic.Field(
        alias="image_file_path", default=None
    )
    image_file_paths: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="image_file_paths", default=None
    )
