# v1.head_swap

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `/path/to/` paths with your local files for `generate`. For `create`, use file paths returned by uploads to the same account.

<!-- CUSTOM DOCS START -->

### Head Swap Generate Workflow <a name="generate"></a>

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
res = client.v1.head_swap.generate(
    assets={
        "body_file_path": "/path/to/1234.png",
        "head_file_path": "/path/to/5678.png",
    },
    name="My Head Swap image",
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
request = client.v1.head_swap.generate(
    assets={
        "body_file_path": "/path/to/1234.png",
        "head_file_path": "/path/to/5678.png",
    },
    name="My Head Swap image",
    resolution="640px",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Head Swap <a name="create"></a>

Swap a head onto a body image. Images start at 10 credits. Cost depends on the selected resolution.

**API Endpoint**: `POST /v1/head-swap`

#### Parameters

| Parameter           | Required | Deprecated | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Example                                                                                    |
| ------------------- | :------: | :--------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `assets`            |    ✓     |     ✗      | Provide the body and head images for head swap                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | `{"body_file_path": "api-assets/id/1234.png", "head_file_path": "api-assets/id/5678.png"}` |
| `└─ body_file_path` |    ✓     |     —      | Image that receives the swapped head. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.   | `"api-assets/id/1234.png"`                                                                 |
| `└─ head_file_path` |    ✓     |     —      | Image of the head to place on the body. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/5678.png"`                                                                 |
| `max_resolution`    |    ✗     |     ✓      | Deprecated: use `resolution`. Still accepted with Qwen Edit as a larger-dimension cap, limited by your plan (up to 2048px). Ignored when `resolution` is provided.                                                                                                                                                                                                                                                                                                                                               | `123`                                                                                      |
| `name`              |    ✗     |     ✗      | Give your image a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                           | `"My Head Swap image"`                                                                     |
| `resolution`        |    ✗     |     ✗      | Use `640px` or omit all size settings for Qwen Image 2.1. It keeps the body image's shape with a 640px long edge. In group photos it targets the largest detected person, and other people may also change. `1k` and `2k` use Qwen Edit and require a paid account.                                                                                                                                                                                                                                              | `"640px"`                                                                                  |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.head_swap.create(
    assets={
        "body_file_path": "api-assets/id/1234.png",
        "head_file_path": "api-assets/id/5678.png",
    },
    name="My Head Swap image",
    resolution="640px",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.head_swap.create(
    assets={
        "body_file_path": "api-assets/id/1234.png",
        "head_file_path": "api-assets/id/5678.png",
    },
    name="My Head Swap image",
    resolution="640px",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1HeadSwapCreateResponse](/magic_hour/types/models/v1_head_swap_create_response.py)

##### Example

```python
{"credits_charged": 10, "frame_cost": 123, "id": "cuid-example"}
```
