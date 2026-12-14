import typing_extensions


class V1VideoImportGenerateBodyAssets(typing_extensions.TypedDict):
    """
    Provide the assets for video import
    """

    image_file_path: typing_extensions.Required[str]
    """
    Poster image shown for the video. This is the path to a local file.

    Note: if the path begins with `api-assets`, it will be assumed to already be uploaded to Magic Hour's storage, and will not be uploaded again.
    """

    video_file_path: typing_extensions.Required[str]
    """
    Video to import. This is the path to a local file.

    Note: if the path begins with `api-assets`, it will be assumed to already be uploaded to Magic Hour's storage, and will not be uploaded again.
    """
