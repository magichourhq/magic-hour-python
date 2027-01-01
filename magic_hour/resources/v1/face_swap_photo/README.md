# v1.face_swap_photo

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `/path/to/` paths with your local files for `generate`. For `create`, use file paths returned by uploads to the same account.

<!-- CUSTOM DOCS START -->

### Face Swap Photo Generate Workflow <a name="generate"></a>

The workflow performs the following action

1. upload local assets to Magic Hour storage. So you can pass in a local path instead of having to upload files yourself
2. trigger a generation
3. poll for a completion status. This is configurable
4. if success, download the output to local directory

> [!TIP]
> This is the recommended way to use the SDK unless you have specific needs where it is necessary to split up the actions.

#### Parameters

In Additional to the parameters listed in the `.create` section below, `.generate` introduces 3 new parameters:

- `wait_for_completion` (bool, default True): Whether to wait for the project to complete.
- `download_outputs` (bool, default True): Whether to download the generated files
- `download_directory` (str, optional): Directory to save downloaded files (defaults to current directory)

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.face_swap_photo.generate(
    assets={
        "face_swap_mode": "all-faces",
        "source_file_path": "/path/to/1234.png",
        "target_file_path": "/path/to/1234.png",
    },
    name="My Face Swap image",
    resolution="640px",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.face_swap_photo.generate(
    assets={
        "face_swap_mode": "all-faces",
        "source_file_path": "/path/to/1234.png",
        "target_file_path": "/path/to/1234.png",
    },
    name="My Face Swap image",
    resolution="640px",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Face Swap Photo <a name="create"></a>

Create a face swap photo. Photos start at 10 credits. Cost depends on the selected resolution.

**API Endpoint**: `POST /v1/face-swap-photo`

#### Parameters

| Parameter             | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Example                                                                                                                       |
| --------------------- | :------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `assets`              |    ✓     | Provide the assets for face swap photo                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | `{"face_swap_mode": "all-faces", "source_file_path": "api-assets/id/1234.png", "target_file_path": "api-assets/id/1234.png"}` |
| `└─ face_mappings`    |    ✗     | This is the array of face mappings used for multiple face swap. The value is required if `face_swap_mode` is `individual-faces`.                                                                                                                                                                                                                                                                                                                                                                                                                                                       | `[{"new_face": "api-assets/id/1234.png", "original_face": "api-assets/id/0-0.png"}]`                                          |
| `└─ face_swap_mode`   |    ✗     | Choose how to swap faces: - **all-faces** (recommended) — swap all detected faces using one replacement image - **individual-faces** — specify exact mappings using `face_mappings`                                                                                                                                                                                                                                                                                                                                                                                                    | `"all-faces"`                                                                                                                 |
| `└─ source_file_path` |    ✗     | This is the image from which the face is extracted. The value is required if `face_swap_mode` is `all-faces`. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/1234.png"`                                                                                                    |
| `└─ target_file_path` |    ✓     | This is the image where the face from the source image will be placed. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.                                        | `"api-assets/id/1234.png"`                                                                                                    |
| `name`                |    ✗     | Give your image a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | `"My Face Swap image"`                                                                                                        |
| `resolution`          |    ✗     | 1k and higher require a paid account. Omit this field to keep the default resolution limit and flat rate.                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `"640px"`                                                                                                                     |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.face_swap_photo.create(
    assets={
        "face_swap_mode": "all-faces",
        "source_file_path": "api-assets/id/1234.png",
        "target_file_path": "api-assets/id/1234.png",
    },
    name="My Face Swap image",
    resolution="640px",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.face_swap_photo.create(
    assets={
        "face_swap_mode": "all-faces",
        "source_file_path": "api-assets/id/1234.png",
        "target_file_path": "api-assets/id/1234.png",
    },
    name="My Face Swap image",
    resolution="640px",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1FaceSwapPhotoCreateResponse](/magic_hour/types/models/v1_face_swap_photo_create_response.py)

##### Example

```python
{"credits_charged": 10, "frame_cost": 123, "id": "cuid-example"}
```
