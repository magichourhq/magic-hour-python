# v1.estimate.image

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script.

### Estimate image credits <a name="list"></a>

Get the credits an image create request charges. Pass `tool` and match the settings you plan to use for creation. For `body-swap`, `resolution` is required. For `ai-image-upscaler`, `scale_factor` is required. Does not create a project or spend credits. It prices the fields passed here. It does not check your plan, your balance or the rest of the create request.

**API Endpoint**: `GET /v1/estimate/image`

#### Parameters

| Parameter      | Required | Description                                                                                                                                                                                                                                                                                   | Example             |
| -------------- | :------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- |
| `tool`         |    ✓     | The create endpoint to price, named by its path. For example `ai-image-editor` for `POST /v1/ai-image-editor`.                                                                                                                                                                                | `"ai-image-editor"` |
| `image_count`  |    ✗     | The `image_count` of the create request. Used by `ai-image-generator`, `ai-image-editor`. Defaults to 1.                                                                                                                                                                                      | `4`                 |
| `mode`         |    ✗     | The `style.mode` of the create request. Used by `ai-image-upscaler`. One of `preserve`, `balanced`, `creative`. Defaults to `balanced`.                                                                                                                                                       | `"string"`          |
| `model`        |    ✗     | The `model` of the create request. Used by `ai-image-generator`, `ai-image-editor`. Omit it or pass `default` for your plan's default model. For `ai-image-editor`, that can overestimate the charge, so name a model.                                                                        | `"nano-banana-2.1"` |
| `resolution`   |    ✗     | The `resolution` of the create request. Used by `ai-image-generator`, `ai-image-editor`, `body-swap`, `head-swap`, `face-swap-photo`. One of `640px`, `1k`, `2k`, `4k`. `ai-image-generator` and `ai-image-editor` default to the resolution the create request uses for your model and plan. | `"2k"`              |
| `scale_factor` |    ✗     | The `scale_factor` of the create request. Used by `ai-image-upscaler`. One of `2`, `4`.                                                                                                                                                                                                       | `123.0`             |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.estimate.image.list(
    tool="ai-image-editor", image_count=4, model="nano-banana-2.1", resolution="2k"
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.estimate.image.list(
    tool="ai-image-editor", image_count=4, model="nano-banana-2.1", resolution="2k"
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1EstimateImageListResponse](/magic_hour/types/models/v1_estimate_image_list_response.py)

##### Example

```python
{"estimated_credits": 150}
```
