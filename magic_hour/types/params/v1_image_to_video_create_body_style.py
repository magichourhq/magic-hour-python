import pydantic
import typing
import typing_extensions


class V1ImageToVideoCreateBodyStyle(typing_extensions.TypedDict):
    """
    Attributed used to dictate the style of the output
    """

    high_quality: typing_extensions.NotRequired[bool]
    """
    Deprecated: Please use `resolution` instead. For backward compatibility, 
    * `false` maps to 720p resolution
    * `true` maps to 1080p resolution
    
    This field will be removed in a future version. Use the `resolution` field to directly specify the resolution.
    """

    prompt: typing_extensions.NotRequired[str]
    """
    Describe the scene. For dialogue or narration, choose a model that supports audio and set `"audio": true` at the top level. The model determines the character limit.
    
    * **`gemini-omni-1.2`**: 10000 characters.
    * **`happywan`**: 10000 characters.
    * **`kling-2.6`**: 2500 characters.
    * **`kling-3.0`**: 2500 characters.
    * **`kling-4.0`**: 10000 characters.
    * **`kling-4.5-preview`**: 16000 characters.
    * **`ltx-2.5`**: 10000 characters.
    * **`minimax-h3`**: 20000 characters.
    * **`seedance-1.5`**: 10000 characters.
    * **`seedance-2.0`**: 10000 characters.
    * **`seedance-2.0-fast`**: 10000 characters.
    * **`seedance-2.0-mini`**: 10000 characters.
    * **`seedance-2.5`**: 10000 characters.
    * **`veo3.1`**: 2500 characters.
    * **`veo3.1-lite`**: 2500 characters.
    * **`wan-2.2`**: 10000 characters.
    * **`wan-3.0`**: 10000 characters.
    
    For `default`, the limit of the automatically selected model applies. Selection depends on your account's model access, resolution, and duration. Specify an explicit model to use a known prompt limit. Prompts exceeding the effective model's limit are rejected, not truncated.
    """

    quality_mode: typing_extensions.NotRequired[
        typing_extensions.Literal["quick", "studio"]
    ]
    """
    DEPRECATED: Please use `resolution` field instead. For backward compatibility:
    * `quick` maps to 720p resolution
    * `studio` maps to 1080p resolution
    
    This field will be removed in a future version. Use the `resolution` field to directly to specify the resolution.
    """


class _SerializerV1ImageToVideoCreateBodyStyle(pydantic.BaseModel):
    """
    Serializer for V1ImageToVideoCreateBodyStyle handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    high_quality: typing.Optional[bool] = pydantic.Field(
        alias="high_quality", default=None
    )
    prompt: typing.Optional[str] = pydantic.Field(alias="prompt", default=None)
    quality_mode: typing.Optional[typing_extensions.Literal["quick", "studio"]] = (
        pydantic.Field(alias="quality_mode", default=None)
    )
