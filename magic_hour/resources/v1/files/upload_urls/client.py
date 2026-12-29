import typing

from magic_hour.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
)
from magic_hour.types import models, params


class UploadUrlsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        items: typing.List[params.V1FilesUploadUrlsCreateBodyItemsItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1FilesUploadUrlsCreateResponse:
        """
        Generate asset upload urls
        
        Generates a list of pre-signed upload URLs for the assets required. This API is only necessary if you want to upload to Magic Hour's storage. Refer to the [Input Files Guide](https://docs.magichour.ai/integration/inputs-and-outputs) for more details.
        
        The response array will match the order of items in the request body.
        
        **Valid file extensions per asset type**:
        - video: mp4, m4v, mov, webm
        - audio: mp3, wav, aac, flac, webm, weba, m4a, opus, ogg, oga, aiff, amr
        - image: png, jpg, jpeg, jpe, jfif, heic, heif, webp, avif, jp2, tiff, tif, bmp
        - gif: gif, webp, webm
        
        > Note: `gif` is only supported for face swap API `video_file_path` field.
        
        To upload an MP4 with `PUT`, run this in Bash from the folder containing `video.mp4`. At the prompt, paste the full `upload_url` for that video, including its query string, without quotes. The URL authorizes the upload. Keep it private and omit your API key.
        
        ```bash
        (
          IFS= read -rsp "Paste upload_url: " upload_url || exit 1
          printf '\n' >&2
          status=$(curl --disable --silent --show-error --globoff --proto '=https' \
            --upload-file video.mp4 --output /dev/null --write-out '%{http_code}' \
            --url "$upload_url") || exit 1
          if [[ "$status" != 2?? ]]; then
            echo "Upload failed (HTTP $status)" >&2
            exit 1
          fi
          echo "Upload complete"
        )
        ```
        
        After the upload succeeds, use the `file_path` from the same response item as your project input.
        
        
        POST /v1/files/upload-urls
        
        Args:
            items: The list of assets to upload. The response array will match the order of items in the request body.
            request_options: Additional options to customize the HTTP request
        
        Returns:
            Success   
        
        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.
        
        Examples:
        ```py
        client.v1.files.upload_urls.create(items=[{"extension": "mp4", "type_": "video"}, {"extension": "mp3", "type_": "audio"}])
        ```
        """
        _json = to_encodable(
            item={"items": items},
            dump_with=params._SerializerV1FilesUploadUrlsCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/files/upload-urls",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1FilesUploadUrlsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncUploadUrlsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        items: typing.List[params.V1FilesUploadUrlsCreateBodyItemsItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V1FilesUploadUrlsCreateResponse:
        """
        Generate asset upload urls
        
        Generates a list of pre-signed upload URLs for the assets required. This API is only necessary if you want to upload to Magic Hour's storage. Refer to the [Input Files Guide](https://docs.magichour.ai/integration/inputs-and-outputs) for more details.
        
        The response array will match the order of items in the request body.
        
        **Valid file extensions per asset type**:
        - video: mp4, m4v, mov, webm
        - audio: mp3, wav, aac, flac, webm, weba, m4a, opus, ogg, oga, aiff, amr
        - image: png, jpg, jpeg, jpe, jfif, heic, heif, webp, avif, jp2, tiff, tif, bmp
        - gif: gif, webp, webm
        
        > Note: `gif` is only supported for face swap API `video_file_path` field.
        
        To upload an MP4 with `PUT`, run this in Bash from the folder containing `video.mp4`. At the prompt, paste the full `upload_url` for that video, including its query string, without quotes. The URL authorizes the upload. Keep it private and omit your API key.
        
        ```bash
        (
          IFS= read -rsp "Paste upload_url: " upload_url || exit 1
          printf '\n' >&2
          status=$(curl --disable --silent --show-error --globoff --proto '=https' \
            --upload-file video.mp4 --output /dev/null --write-out '%{http_code}' \
            --url "$upload_url") || exit 1
          if [[ "$status" != 2?? ]]; then
            echo "Upload failed (HTTP $status)" >&2
            exit 1
          fi
          echo "Upload complete"
        )
        ```
        
        After the upload succeeds, use the `file_path` from the same response item as your project input.
        
        
        POST /v1/files/upload-urls
        
        Args:
            items: The list of assets to upload. The response array will match the order of items in the request body.
            request_options: Additional options to customize the HTTP request
        
        Returns:
            Success   
        
        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.
        
        Examples:
        ```py
        await client.v1.files.upload_urls.create(items=[{"extension": "mp4", "type_": "video"}, {"extension": "mp3", "type_": "audio"}])
        ```
        """
        _json = to_encodable(
            item={"items": items},
            dump_with=params._SerializerV1FilesUploadUrlsCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/files/upload-urls",
            auth_names=["bearerAuth"],
            json=_json,
            cast_to=models.V1FilesUploadUrlsCreateResponse,
            request_options=request_options or default_request_options(),
        )
