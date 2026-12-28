# v1.ai_image_upscaler

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `/path/to/` paths with your local files for `generate`. For `create`, use file paths returned by uploads to the same account.

<!-- CUSTOM DOCS START -->

### Ai Image Upscaler Generate Workflow <a name="generate"></a>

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
res = client.v1.ai_image_upscaler.generate(
    assets={"image_file_path": "/path/to/1234.png"},
    scale_factor=2.0,
    name="My Image Upscaler image",
    style={"mode": "preserve"},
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
request = client.v1.ai_image_upscaler.generate(
    assets={"image_file_path": "/path/to/1234.png"},
    scale_factor=2.0,
    name="My Image Upscaler image",
    style={"mode": "preserve"},
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### AI Image Upscaler <a name="create"></a>

Upscale your image using AI. Each 2x upscale costs 50 credits for balanced/creative modes, and 25 credits for preserve. 4x upscale costs 200 and 100 credits respectively.

**API Endpoint**: `POST /v1/ai-image-upscaler`

#### Parameters

| Parameter            | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Example                                             |
| -------------------- | :------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------- |
| `assets`             |    ✓     | Provide the assets for upscaling                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | `{"image_file_path": "api-assets/id/1234.png"}`     |
| `└─ image_file_path` |    ✓     | The image to upscale, up to 4096 pixels on each side. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/1234.png"`                          |
| `scale_factor`       |    ✓     | Set the scale factor to 2 or 4. On Free, use 2 unless you've bought a qualifying credit pack or completed an Auto Reload. Either purchase unlocks 4x upscaling. Creator, Pro, and Business support both scale factors.                                                                                                                                                                                                                                                                                                         | `2.0`                                               |
| `name`               |    ✗     | Give your image a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `"My Image Upscaler image"`                         |
| `style`              |    ✗     | Style settings for the upscale. Use `mode` (`"preserve"`, `"balanced"`, or `"creative"`). Defaults to `"balanced"`.                                                                                                                                                                                                                                                                                                                                                                                                            | `{"mode": "preserve"}`                              |
| `└─ enhancement`     |    ✗     | Deprecated: use `mode` instead. `"Resemblance"` maps to `"preserve"`. `"Balanced"` and `"Creative"` map to the same-named modes.                                                                                                                                                                                                                                                                                                                                                                                               | `"Balanced"`                                        |
| `└─ mode`            |    ✗     | The upscaling mode. `"preserve"` uses the fast pro pipeline (1× credit multiplier). `"balanced"` and `"creative"` use the creative pipeline (2× credit multiplier). `"pro"` is deprecated and maps to `"preserve"`. Defaults to `"balanced"`.                                                                                                                                                                                                                                                                                  | `"preserve"`                                        |
| `└─ prompt`          |    ✗     | A prompt to guide the final image. Only used when mode is `creative`.                                                                                                                                                                                                                                                                                                                                                                                                                                                          | `"Enhance fine details and keep the image natural"` |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.ai_image_upscaler.create(
    assets={"image_file_path": "api-assets/id/1234.png"},
    scale_factor=2.0,
    name="My Image Upscaler image",
    style={"mode": "preserve"},
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.ai_image_upscaler.create(
    assets={"image_file_path": "api-assets/id/1234.png"},
    scale_factor=2.0,
    name="My Image Upscaler image",
    style={"mode": "preserve"},
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1AiImageUpscalerCreateResponse](/magic_hour/types/models/v1_ai_image_upscaler_create_response.py)

##### Example

```python
{"credits_charged": 25, "frame_cost": 123, "id": "cuid-example"}
```
