# v1.animation

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `/path/to/` paths with your local files for `generate`. For `create`, use file paths returned by uploads to the same account.

<!-- CUSTOM DOCS START -->

### Animation Generate Workflow <a name="generate"></a>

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
res = client.v1.animation.generate(
    assets={
        "audio_file_path": "/path/to/1234.mp3",
        "audio_source": "file",
        "image_file_path": "/path/to/1234.png",
    },
    end_seconds=5.0,
    fps=12.0,
    height=512,
    style={
        "art_style": "Painterly Illustration",
        "art_style_custom": "Watercolor painting with soft pastel colors",
        "camera_effect": "Simple Zoom In",
        "prompt": "Cyberpunk city",
        "prompt_type": "custom",
        "transition_speed": 5,
    },
    width=512,
    name="My Animation video",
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
request = client.v1.animation.generate(
    assets={
        "audio_file_path": "/path/to/1234.mp3",
        "audio_source": "file",
        "image_file_path": "/path/to/1234.png",
    },
    end_seconds=5.0,
    fps=12.0,
    height=512,
    style={
        "art_style": "Painterly Illustration",
        "art_style_custom": "Watercolor painting with soft pastel colors",
        "camera_effect": "Simple Zoom In",
        "prompt": "Cyberpunk city",
        "prompt_type": "custom",
        "transition_speed": 5,
    },
    width=512,
    name="My Animation video",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Animation <a name="create"></a>

Create a Animation video. The estimated frame cost is calculated based on the `fps` and `end_seconds` input.

**API Endpoint**: `POST /v1/animation`

#### Parameters

| Parameter             | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Example                                                                                                                                                                                                                     |
| --------------------- | :------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `assets`              |    ✓     | Provide the assets for animation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `{"audio_file_path": "api-assets/id/1234.mp3", "audio_source": "file", "image_file_path": "api-assets/id/1234.png"}`                                                                                                        |
| `└─ audio_file_path`  |    ✗     | The path of the input audio. This field is required if `audio_source` is `file`. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/1234.mp3"`                                                                                                                                                                                                  |
| `└─ audio_source`     |    ✓     | Optionally add an audio source if you'd like to incorporate audio into your video                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `"file"`                                                                                                                                                                                                                    |
| `└─ image_file_path`  |    ✗     | An initial image to use a the first frame of the video. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.                          | `"api-assets/id/1234.png"`                                                                                                                                                                                                  |
| `└─ youtube_url`      |    ✗     | Using a youtube video as the input source. This field is required if `audio_source` is `youtube`                                                                                                                                                                                                                                                                                                                                                                                                                                                          | `"http://www.example.com"`                                                                                                                                                                                                  |
| `end_seconds`         |    ✓     | This value determines the duration of the output video.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | `5.0`                                                                                                                                                                                                                       |
| `fps`                 |    ✓     | The desire output video frame rate                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | `12.0`                                                                                                                                                                                                                      |
| `height`              |    ✓     | The height of the final output video. The maximum height depends on your subscription. Please refer to our [pricing page](https://magichour.ai/pricing) for more details                                                                                                                                                                                                                                                                                                                                                                                  | `512`                                                                                                                                                                                                                       |
| `style`               |    ✓     | Defines the style of the output video                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `{"art_style": "Painterly Illustration", "art_style_custom": "Watercolor painting with soft pastel colors", "camera_effect": "Simple Zoom In", "prompt": "Cyberpunk city", "prompt_type": "custom", "transition_speed": 5}` |
| `└─ art_style`        |    ✓     | The art style used to create the output video                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | `"Painterly Illustration"`                                                                                                                                                                                                  |
| `└─ art_style_custom` |    ✗     | Describe custom art style. This field is required if `art_style` is `Custom`                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | `"Watercolor painting with soft pastel colors"`                                                                                                                                                                             |
| `└─ camera_effect`    |    ✓     | The camera effect used to create the output video                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `"Simple Zoom In"`                                                                                                                                                                                                          |
| `└─ prompt`           |    ✗     | The prompt used for the video. Prompt is required if `prompt_type` is `custom`. Otherwise this value is ignored                                                                                                                                                                                                                                                                                                                                                                                                                                           | `"Cyberpunk city"`                                                                                                                                                                                                          |
| `└─ prompt_type`      |    ✓     | * `custom` - Use your own prompt for the video. * `use_lyrics` - Use the lyrics of the audio to create the prompt. If this option is selected, then `assets.audio_source` must be `file` or `youtube`. * `ai_choose` - Let AI write the prompt. If this option is selected, then `assets.audio_source` must be `file` or `youtube`.                                                                                                                                                                                                                       | `"custom"`                                                                                                                                                                                                                  |
| `└─ transition_speed` |    ✓     | Change determines how quickly the video's content changes across frames. * Higher = more rapid transitions. * Lower = more stable visual experience.                                                                                                                                                                                                                                                                                                                                                                                                      | `5`                                                                                                                                                                                                                         |
| `width`               |    ✓     | The width of the final output video. The maximum width depends on your subscription. Please refer to our [pricing page](https://magichour.ai/pricing) for more details                                                                                                                                                                                                                                                                                                                                                                                    | `512`                                                                                                                                                                                                                       |
| `name`                |    ✗     | Give your video a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | `"My Animation video"`                                                                                                                                                                                                      |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.animation.create(
    assets={
        "audio_file_path": "api-assets/id/1234.mp3",
        "audio_source": "file",
        "image_file_path": "api-assets/id/1234.png",
    },
    end_seconds=5.0,
    fps=12.0,
    height=512,
    style={
        "art_style": "Painterly Illustration",
        "art_style_custom": "Watercolor painting with soft pastel colors",
        "camera_effect": "Simple Zoom In",
        "prompt": "Cyberpunk city",
        "prompt_type": "custom",
        "transition_speed": 5,
    },
    width=512,
    name="My Animation video",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.animation.create(
    assets={
        "audio_file_path": "api-assets/id/1234.mp3",
        "audio_source": "file",
        "image_file_path": "api-assets/id/1234.png",
    },
    end_seconds=5.0,
    fps=12.0,
    height=512,
    style={
        "art_style": "Painterly Illustration",
        "art_style_custom": "Watercolor painting with soft pastel colors",
        "camera_effect": "Simple Zoom In",
        "prompt": "Cyberpunk city",
        "prompt_type": "custom",
        "transition_speed": 5,
    },
    width=512,
    name="My Animation video",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1AnimationCreateResponse](/magic_hour/types/models/v1_animation_create_response.py)

##### Example

```python
{"credits_charged": 450, "estimated_frame_cost": 123, "id": "cuid-example"}
```
