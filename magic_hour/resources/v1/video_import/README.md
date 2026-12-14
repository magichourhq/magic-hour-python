# v1.video_import

## Module Functions

<!-- CUSTOM DOCS START -->

### Video Import Generate Workflow <a name="generate"></a>

The workflow performs the following action

1. upload local assets to Magic Hour storage. So you can pass in a local path instead of having to upload files yourself
2. trigger a generation
3. poll for a completion status. This is configurable
4. if success, download the output to local directory

> [!TIP]
> This is the recommended way to use the SDK unless you have specific needs where it is necessary to split up the actions.

#### Parameters

In addition to the parameters listed in the `.create` section below, `.generate` introduces 3 new parameters:

- `wait_for_completion` (bool, default True): Whether to wait for the project to complete.
- `download_outputs` (bool, default True): Whether to download the generated files
- `download_directory` (str, optional): Directory to save downloaded files (defaults to current directory)

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_import.generate(
    assets={"image_file_path": "/path/to/1234.png", "video_file_path": "/path/to/1234.mp4"},
    end_seconds=5.0,
    name="My Video Import video",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
```

#### Asynchronous Client

```python
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
res = await client.v1.video_import.generate(
    assets={"image_file_path": "/path/to/1234.png", "video_file_path": "/path/to/1234.mp4"},
    end_seconds=5.0,
    name="My Video Import video",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
```

<!-- CUSTOM DOCS END -->

### Import Video <a name="create"></a>

Turn an uploaded video into a completed video project, so it can be downloaded and appears in the project history. Nothing is generated and no credits are charged.

**API Endpoint**: `POST /v1/video-import`

#### Parameters

| Parameter            | Required | Description                                                                      | Example                                                      |
| -------------------- | :------: | -------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| `assets`             |    ✓     |                                                                                  | `{"image_file_path": "string", "video_file_path": "string"}` |
| `└─ image_file_path` |    ✓     | Poster image shown for the video. The file_path returned by the upload urls API. | `"string"`                                                   |
| `└─ video_file_path` |    ✓     | Video to import. The file_path returned by the upload urls API.                  | `"string"`                                                   |
| `end_seconds`        |    ✓     | End time of your clip (seconds). Must be greater than start_seconds.             | `5.0`                                                        |
| `name`               |    ✗     | Give your video a custom name for easy identification.                           | `"My Video Import video"`                                    |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_import.create(
    assets={"image_file_path": "string", "video_file_path": "string"},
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
    assets={"image_file_path": "string", "video_file_path": "string"},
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
