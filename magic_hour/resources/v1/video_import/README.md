# v1.video_import

## Module Functions

### Import Video <a name="create"></a>

Turn an uploaded video into a completed video project, so it can be downloaded and appears in the project history. Nothing is generated and no credits are charged.

**API Endpoint**: `POST /v1/video-import`

#### Parameters

| Parameter            | Required | Description                                                                      | Example                                                                                      |
| -------------------- | :------: | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `assets`             |    ✓     |                                                                                  | `{"image_file_path": "api-assets/id/1234.png", "video_file_path": "api-assets/id/1234.mp4"}` |
| `└─ image_file_path` |    ✓     | Poster image shown for the video. The file_path returned by the upload urls API. | `"api-assets/id/1234.png"`                                                                   |
| `└─ video_file_path` |    ✓     | Video to import. The file_path returned by the upload urls API.                  | `"api-assets/id/1234.mp4"`                                                                   |
| `end_seconds`        |    ✓     | End time of your clip (seconds). Must be greater than start_seconds.             | `5.0`                                                                                        |
| `name`               |    ✗     | Give your video a custom name for easy identification.                           | `"My Video Import video"`                                                                    |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_import.create(
    assets={
        "image_file_path": "api-assets/id/1234.png",
        "video_file_path": "api-assets/id/1234.mp4",
    },
    end_seconds=5.0,
    name="My Video Import video",
)
```

#### Asynchronous Client

```python
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
res = await client.v1.video_import.create(
    assets={
        "image_file_path": "api-assets/id/1234.png",
        "video_file_path": "api-assets/id/1234.mp4",
    },
    end_seconds=5.0,
    name="My Video Import video",
)
```

#### Response

##### Type

[V1VideoImportCreateResponse](/magic_hour/types/models/v1_video_import_create_response.py)

##### Example

```python
{"credits_charged": 450, "estimated_frame_cost": 123, "id": "cuid-example"}
```
