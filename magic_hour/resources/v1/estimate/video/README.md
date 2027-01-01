# v1.estimate.video

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script.

### Estimate video credits <a name="list"></a>

Get the credits a video create request charges when it is submitted. Pass `tool` and `end_seconds`. For `ai-ugc-ad`, the estimate requires a specific `model` and `resolution` even when the create request can use defaults. For `audio-to-video` and `ai-video-upscaler`, `resolution` is required. Match the settings you plan to use for creation. For `image-to-video` and `text-to-video`, send the returned `model` and `resolution` in the create request to keep this price, because buying credits or changing plans can change the defaults. Tools billed per frame charge an estimate at submission, assuming 30 fps for an uploaded video, and settle to the frames that render. Does not create a project or spend credits. It prices the fields passed here. It does not check whether your plan allows the request, your balance or the rest of the create request.

**API Endpoint**: `GET /v1/estimate/video`

#### Parameters

| Parameter             | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                               | Example            |
| --------------------- | :------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| `end_seconds`         |    ✓     | The `end_seconds` of the create request. Used by every tool.                                                                                                                                                                                                                                                                                                                                                                                              | `5.0`              |
| `tool`                |    ✓     | The create endpoint to price, named by its path. For example `image-to-video` for `POST /v1/image-to-video`.                                                                                                                                                                                                                                                                                                                                              | `"image-to-video"` |
| `audio`               |    ✗     | The `audio` of the create request. Used by `image-to-video`, `text-to-video`. Defaults to `false`.                                                                                                                                                                                                                                                                                                                                                        | `True`             |
| `has_references`      |    ✗     | Whether the create request sends `references`. If any is a video, set `has_video_reference` instead, which implies this and prices the video input. Used by `text-to-video`, where it can change the model that `default` selects. Defaults to `false`.                                                                                                                                                                                                   | `True`             |
| `has_video_reference` |    ✗     | Whether any of the create request's `references` is a video. Used by `text-to-video`. Defaults to `false`.                                                                                                                                                                                                                                                                                                                                                | `True`             |
| `mode`                |    ✗     | The `style.mode` of the create request. Used by `character-replace`. Defaults to `replace`.                                                                                                                                                                                                                                                                                                                                                               | `"animate"`        |
| `model`               |    ✗     | The `model` of the create request. Used by `image-to-video`, `text-to-video`, `ai-ugc-ad`, `ai-video-editor`, `character-replace`. `image-to-video` and `text-to-video` default to `default`, the model the create request picks for your plan, resolution and duration. For `ai-video-editor`, omit the model or pass `default` to price the plan default. For `character-replace`, omit the model to price `wan-animate`, the create request's default. | `"kling-3.0"`      |
| `resolution`          |    ✗     | The `resolution` of the create request. Used by `image-to-video`, `text-to-video`, `ai-ugc-ad`, `ai-video-editor`, `character-replace`, `audio-to-video`, `ai-video-translator`, `ai-video-upscaler`, `face-swap`. `image-to-video`, `text-to-video`, `ai-video-editor` and `character-replace` default to the resolution the create request uses for your model and plan. `ai-video-translator` and `face-swap` default to `480p`.                       | `"720p"`           |
| `start_seconds`       |    ✗     | The `start_seconds` of the create request, for tools whose create request has it. Defaults to 0.                                                                                                                                                                                                                                                                                                                                                          | `123.0`            |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.estimate.video.list(
    end_seconds=5.0, tool="image-to-video", model="kling-3.0", resolution="720p"
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.estimate.video.list(
    end_seconds=5.0, tool="image-to-video", model="kling-3.0", resolution="720p"
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1EstimateVideoListResponse](/magic_hour/types/models/v1_estimate_video_list_response.py)

##### Example

```python
{"estimated_credits": 150, "model": "ltx-2.5", "resolution": "480p"}
```
