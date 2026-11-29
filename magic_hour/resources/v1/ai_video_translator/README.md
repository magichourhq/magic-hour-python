# v1.ai_video_translator

## Module Functions

<!-- CUSTOM DOCS START -->

### Generate video translation <a name="generate"></a>

`generate` uploads a local video, creates a translation job, waits for completion, and downloads the output. `assets.video_file_path` also accepts a URL or previously uploaded `api-assets` path. Set `wait_for_completion=False` or `download_outputs=False` to skip either step.

```python
from magic_hour import Client

client = Client(token="YOUR_API_TOKEN")
res = client.v1.ai_video_translator.generate(
    assets={"video_file_path": "/path/to/video.mp4"},
    end_seconds=5.0,
    target_language="Spanish",
    start_seconds=0.0,
)
```

Async clients support the same arguments with `await client.v1.ai_video_translator.generate(...)`.

<!-- CUSTOM DOCS END -->

### AI Video Translator <a name="create"></a>

Dub a source video's speech into a supported target language while preserving the speaker's voice and synchronizing lip movements. Supply assets.video_file_path, target_language and end_seconds; start_seconds selects the segment's start. Translation, voice preservation and lip sync are included in one operation, so separate voice cloning and lip-sync jobs are unnecessary for the same dub. For an already prepared replacement recording, use the Lip Sync API instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for current language, duration, resolution and plan constraints. Review translated meaning, voice likeness and lip timing in the finished video.

**API Endpoint**: `POST /v1/ai-video-translator`

#### Parameters

| Parameter            | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                    | Example                                         |
| -------------------- | :------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| `assets`             |    ✓     | Source video for the translation job.                                                                                                                                                                                                                                                                                                                                                                                          | `{"video_file_path": "api-assets/id/1234.mp4"}` |
| `└─ video_file_path` |    ✓     | Source video containing the speech to translate. This value is either - a direct URL to the file. The URL path must end in a supported file extension. - `file_path` field from the response of the [upload urls API](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls). See the [file upload guide](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls#input-file) for details. | `"api-assets/id/1234.mp4"`                      |
| `end_seconds`        |    ✓     | End time of your clip (seconds). Must be greater than start_seconds. The clip must be 1-30 seconds long.                                                                                                                                                                                                                                                                                                                       | `5.0`                                           |
| `target_language`    |    ✓     | Language to translate the video's speech into.                                                                                                                                                                                                                                                                                                                                                                                 | `"Spanish"`                                     |
| `name`               |    ✗     | Give your video a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                         | `"My Video Translator video"`                   |
| `resolution`         |    ✗     | Output video resolution. Defaults to 480p. 720p and 1080p require a paid plan.                                                                                                                                                                                                                                                                                                                                                 | `"480p"`                                        |
| `start_seconds`      |    ✗     | Start time of your clip (seconds). Must be ≥ 0.                                                                                                                                                                                                                                                                                                                                                                                | `0.0`                                           |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.ai_video_translator.create(
    assets={"video_file_path": "api-assets/id/1234.mp4"},
    end_seconds=5.0,
    target_language="Spanish",
    name="My Video Translator video",
    resolution="480p",
    start_seconds=0.0,
)
```

#### Asynchronous Client

```python
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
res = await client.v1.ai_video_translator.create(
    assets={"video_file_path": "api-assets/id/1234.mp4"},
    end_seconds=5.0,
    target_language="Spanish",
    name="My Video Translator video",
    resolution="480p",
    start_seconds=0.0,
)
```

#### Response

##### Type

[V1AiVideoTranslatorCreateResponse](/magic_hour/types/models/v1_ai_video_translator_create_response.py)

##### Example

```python
{"credits_charged": 450, "estimated_frame_cost": 123, "id": "cuid-example"}
```
