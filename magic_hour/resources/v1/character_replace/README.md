# v1.character_replace

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `/path/to/` paths with your local files for `generate`. For `create`, use file paths returned by uploads to the same account.

<!-- CUSTOM DOCS START -->

### Character Replace Generate Workflow <a name="generate"></a>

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
res = client.v1.character_replace.generate(
    assets={
        "image_file_path": "/path/to/5678.png",
        "video_file_path": "/path/to/1234.mp4",
    },
    end_seconds=5.0,
    model="wan-animate",
    name="My Character Replace video",
    resolution="480p",
    start_seconds=0.0,
    style={"mode": "replace", "selection_mode": "auto"},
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
request = client.v1.character_replace.generate(
    assets={
        "image_file_path": "/path/to/5678.png",
        "video_file_path": "/path/to/1234.mp4",
    },
    end_seconds=5.0,
    model="wan-animate",
    name="My Character Replace video",
    resolution="480p",
    start_seconds=0.0,
    style={"mode": "replace", "selection_mode": "auto"},
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Character Replace <a name="create"></a>

Recast a subject in existing footage or transfer its motion onto a reference character. Supply assets.video_file_path, assets.image_file_path and the selected start_seconds/end_seconds interval. style.mode replace substitutes the subject in the source scene; animate transfers the performance onto the reference image's character and composition. For face-only identity changes that retain the source body and clothing, use Face Swap Video instead. Costs credits and returns a project ID; poll GET /v1/video-projects/{id} for status and downloads. Read the parameter definitions for model-dependent duration, resolution, prompt direction and subject-selection controls. Review the intended subject, character likeness, action timing and scene continuity.

**API Endpoint**: `POST /v1/character-replace`

#### Parameters

| Parameter            | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Example                                                                                      |
| -------------------- | :------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `assets`             |    ✓     | Source video and reference character image for the job.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `{"image_file_path": "api-assets/id/5678.png", "video_file_path": "api-assets/id/1234.mp4"}` |
| `└─ image_file_path` |    ✓     | Reference character image used as the replacement or animation target. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.                                                                                                                                                             | `"api-assets/id/5678.png"`                                                                   |
| `└─ video_file_path` |    ✓     | Source video containing the subject to replace or animate. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.                                                                                                                                                                         | `"api-assets/id/1234.mp4"`                                                                   |
| `end_seconds`        |    ✓     | End time of your clip (seconds). Must be greater than start_seconds.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | `5.0`                                                                                        |
| `model`              |    ✗     | Model to use. Defaults to `wan-animate`. * **`wan-animate`**: 480p, 720p. Supports `points` subject selection. * **`kling-3.0`**: 720p, 1080p. Clips of 3–30 seconds in `animate` mode or 3–10 seconds in `replace` mode. Picks the main person automatically, so `points` are rejected. * **`kling-4.0`**: 720p, 1080p. Clips of 3–30 seconds in `replace` mode. Picks the main person automatically, so `points` are rejected. * **`minimax-h3`**: 480p, 720p, 1080p. Clips of 1–60 seconds in `animate` mode or 1–30 seconds in `replace` mode. Subject `points` are `replace`-only; `animate` with `selection_mode` `point` returns 422, and with `auto` or no `selection_mode` the points are ignored. | `"wan-animate"`                                                                              |
| `name`               |    ✗     | Give your video a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | `"My Character Replace video"`                                                               |
| `resolution`         |    ✗     | Output video resolution. Must be supported by `model`. Defaults to the lowest resolution available on your plan for that model.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | `"480p"`                                                                                     |
| `start_seconds`      |    ✗     | Start time of your clip (seconds). Must be ≥ 0.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | `0.0`                                                                                        |
| `style`              |    ✗     | Optional style controls for replace vs animate mode and subject selection.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | `{"mode": "replace", "selection_mode": "auto"}`                                              |
| `└─ mode`            |    ✗     | Processing mode. `replace` swaps the detected subject with your reference character. `animate` transfers motion from the video onto your character image.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | `"replace"`                                                                                  |
| `└─ points`          |    ✗     | On-frame markers for manual subject selection. Required when `selection_mode` is `point`. Ignored when `selection_mode` is `auto` or omitted. Rejected for models without subject selection (supported by `wan-animate`, `minimax-h3`). `minimax-h3` subject `points` are `replace`-only; `animate` with `selection_mode` `point` returns 422, and with `auto` or no `selection_mode` the points are ignored. MiniMax H3 manual replacement accepts 1 to 10 points; each must satisfy `start_seconds <= time_seconds < end_seconds`.                                                                                                                                                                        | `[{"position_x": 320, "position_y": 180, "time_seconds": 2.5}]`                              |
| `└─ prompt`          |    ✗     | Optional direction. Supported by kling-3.0, kling-4.0, minimax-h3. Maximum length in characters: `kling-3.0` 2,090 in replace mode and 2,500 in animate mode; `kling-4.0` 10,000; `minimax-h3` 2,000. Longer prompts are rejected with 422 before the project is created. For MiniMax H3 in replace mode, ignored and not saved when `selection_mode` is `point`; applies only to automatic person selection.                                                                                                                                                                                                                                                                                               | `"string"`                                                                                   |
| `└─ selection_mode`  |    ✗     | How to locate the subject in the source video. `auto` detects a person automatically. `point` uses your `points` to mark the subject and is supported by `wan-animate`, `minimax-h3`. `minimax-h3` subject `points` are `replace`-only; `animate` with `selection_mode` `point` returns 422, and with `auto` or no `selection_mode` the points are ignored. Defaults to `auto`.                                                                                                                                                                                                                                                                                                                             | `"auto"`                                                                                     |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.character_replace.create(
    assets={
        "image_file_path": "api-assets/id/5678.png",
        "video_file_path": "api-assets/id/1234.mp4",
    },
    end_seconds=5.0,
    model="wan-animate",
    name="My Character Replace video",
    resolution="480p",
    start_seconds=0.0,
    style={"mode": "replace", "selection_mode": "auto"},
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.character_replace.create(
    assets={
        "image_file_path": "api-assets/id/5678.png",
        "video_file_path": "api-assets/id/1234.mp4",
    },
    end_seconds=5.0,
    model="wan-animate",
    name="My Character Replace video",
    resolution="480p",
    start_seconds=0.0,
    style={"mode": "replace", "selection_mode": "auto"},
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1CharacterReplaceCreateResponse](/magic_hour/types/models/v1_character_replace_create_response.py)

##### Example

```python
{"credits_charged": 450, "estimated_frame_cost": 123, "id": "cuid-example"}
```
