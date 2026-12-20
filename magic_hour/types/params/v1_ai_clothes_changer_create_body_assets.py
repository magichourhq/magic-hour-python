import pydantic
import typing
import typing_extensions


class V1AiClothesChangerCreateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the assets for clothes changer
    """

    garment_file_path: typing_extensions.Required[str]
    """
    The image of the outfit. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """

    garment_type: typing_extensions.NotRequired[
        typing_extensions.Literal[
            "dresses", "entire_outfit", "lower_body", "upper_body"
        ]
    ]
    """
    Type of clothing item to swap. If not provided, swaps the entire outfit. 
    * `upper_body` - for shirts/jackets 
    * `lower_body` - for pants/skirts 
    * `dresses` - for entire outfit (deprecated, use `entire_outfit` instead) 
    * `entire_outfit` - for entire outfit
    """

    person_file_path: typing_extensions.Required[str]
    """
    The image with the person. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files).
    
    - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters.
    - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.
    """


class _SerializerV1AiClothesChangerCreateBodyAssets(pydantic.BaseModel):
    """
    Serializer for V1AiClothesChangerCreateBodyAssets handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    garment_file_path: str = pydantic.Field(
        alias="garment_file_path",
    )
    garment_type: typing.Optional[
        typing_extensions.Literal[
            "dresses", "entire_outfit", "lower_body", "upper_body"
        ]
    ] = pydantic.Field(alias="garment_type", default=None)
    person_file_path: str = pydantic.Field(
        alias="person_file_path",
    )
