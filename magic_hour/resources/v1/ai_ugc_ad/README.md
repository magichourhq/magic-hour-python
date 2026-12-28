# v1.ai_ugc_ad

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. For `create`, use file paths returned by uploads to the same account.

### AI UGC Ad Generator <a name="create"></a>

Create a spoken presenter or ad video from a prepared image, approved script and end_seconds. Supply the image in assets.image_file_path. Synthesized dialogue is included; separate speech generation and lip sync are unnecessary for the same operation. Reuse an approved image directly; use Image Editor only for a requested visual change or a source problem that prevents the shot. For a supplied portrait and an existing recording whose performance must be preserved, use AI Talking Photo instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for model, script, duration, resolution and plan constraints. Review presenter/product likeness, spoken claims and the complete final word; exact voice matching is not promised.

**API Endpoint**: `POST /v1/ai-ugc-ad`

#### Parameters

| Parameter               | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Example                                          |
| ----------------------- | :------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| `assets`                |    ✓     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `{"image_file_path": "api-assets/id/image.jpg"}` |
| `└─ image_file_path`    |    ✓     | Prepared image to animate. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/image.jpg"`                      |
| `end_seconds`           |    ✓     | Video duration in seconds. Supported values by model: * kling-3.0: 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 seconds. * ltx-2.5: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60 seconds. * veo3.1: 4, 6, 8, 15, 22, 29, 36, 43, 50, 57, 64, 71, 78, 85, 92, 99, 106, 113, 120, 127, 134, 141 seconds. Free plans are limited to 5 seconds unless a credit pack has been purchased.                                                                                         | `4.0`                                            |
| `script`                |    ✓     | The words the actor should speak. Character limits apply after trimming: * kling-3.0: 2304 characters. * ltx-2.5: 9804 characters. * veo3.1: 2500 characters. LTX and Kling dialogue wrappers count toward their model prompt limit.                                                                                                                                                                                                                                                                | `"Meet your new everyday essential."`            |
| `additional_properties` |    ✗     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `{}`                                             |
| `model`                 |    ✗     | Defaults to kling-3.0 on paid plans and ltx-2.5 on free plans.                                                                                                                                                                                                                                                                                                                                                                                                                                      | `"ltx-2.5"`                                      |
| `resolution`            |    ✗     | Defaults to 720p on paid plans and 480p on free plans. Unsupported model/resolution combinations and resolutions unavailable for your plan are rejected.                                                                                                                                                                                                                                                                                                                                            | `"480p"`                                         |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.ai_ugc_ad.create(
    assets={"image_file_path": "api-assets/id/image.jpg"},
    end_seconds=4.0,
    script="Meet your new everyday essential.",
    model="ltx-2.5",
    resolution="480p",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.ai_ugc_ad.create(
    assets={"image_file_path": "api-assets/id/image.jpg"},
    end_seconds=4.0,
    script="Meet your new everyday essential.",
    model="ltx-2.5",
    resolution="480p",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1AiUgcAdCreateResponse](/magic_hour/types/models/v1_ai_ugc_ad_create_response.py)

##### Example

```python
{"credits_charged": 450, "estimated_frame_cost": 123, "id": "cuid-example"}
```
