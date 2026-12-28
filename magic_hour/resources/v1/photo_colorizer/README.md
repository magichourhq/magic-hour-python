# v1.photo_colorizer

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `/path/to/` paths with your local files for `generate`. For `create`, use file paths returned by uploads to the same account.

<!-- CUSTOM DOCS START -->

### Photo Colorizer Generate Workflow <a name="generate"></a>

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
res = client.v1.photo_colorizer.generate(
    assets={"image_file_path": "/path/to/1234.png"},
    name="My Photo Colorizer image",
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
request = client.v1.photo_colorizer.generate(
    assets={"image_file_path": "/path/to/1234.png"},
    name="My Photo Colorizer image",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Photo Colorizer <a name="create"></a>

Colorize image. Each image costs 10 credits.

**API Endpoint**: `POST /v1/photo-colorizer`

#### Parameters

| Parameter            | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Example                                         |
| -------------------- | :------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| `assets`             |    ✓     | Provide the assets for photo colorization                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | `{"image_file_path": "api-assets/id/1234.png"}` |
| `└─ image_file_path` |    ✓     | The image used to generate the colorized image. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/1234.png"`                      |
| `name`               |    ✗     | Give your image a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | `"My Photo Colorizer image"`                    |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.photo_colorizer.create(
    assets={"image_file_path": "api-assets/id/1234.png"},
    name="My Photo Colorizer image",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.photo_colorizer.create(
    assets={"image_file_path": "api-assets/id/1234.png"},
    name="My Photo Colorizer image",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1PhotoColorizerCreateResponse](/magic_hour/types/models/v1_photo_colorizer_create_response.py)

##### Example

```python
{"credits_charged": 10, "frame_cost": 123, "id": "cuid-example"}
```
