# Magic Hour Python SDK

Requires Python 3.10 or newer.

[![PyPI - Version](https://img.shields.io/pypi/v/magic_hour)](https://pypi.org/project/magic_hour/)

The Magic Hour Python Library provides convenient access to the Magic Hour API. This library offers both synchronous and asynchronous clients powered by [httpx](https://github.com/encode/httpx).

## Documentation

For full documentation of all APIs, please visit https://docs.magichour.ai

If you have any questions, please reach out to us via [discord](https://discord.gg/JX5rgsZaJp).

## Install

On macOS and Linux, create and activate a virtual environment from your project directory. On Debian or Ubuntu, install `python3-venv` if Python can't create the environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install magic_hour
```

On Windows, [create and activate a virtual environment](https://docs.python.org/3/tutorial/venv.html#creating-virtual-environments) and run the same install command. If you already have an active virtual environment, run the install command there.

## Cookbook

For end-to-end examples demonstrating all available Magic Hour APIs, check out our interactive Google Colab cookbook:

- **Interactive Notebook**: [Magic Hour API Cookbook](https://colab.research.google.com/drive/1NTHL_lr_s-qBJ-mSecSXPzRLi9_V5JiU?usp=sharing)

The cookbook includes:

- Setup instructions
- Examples for all available APIs (image generation, face swap, lip sync, video generation, and more)
- Display helpers for previewing outputs
- Production-ready patterns and best practices

## Synchronous Client Usage

[Generate an API key](https://magichour.ai/developer), then save this as `quickstart.py`:

```python
from os import getenv

from magic_hour import Client

client = Client(token=getenv("API_TOKEN"))

response = client.v1.text_to_video.generate(
    name="Text to Video quickstart",
    model="minimax-h3",
    resolution="480p",
    aspect_ratio="16:9",
    end_seconds=5,
    style={"prompt": "a dog running through a meadow"},
    wait_for_completion=True,
    download_outputs=True,
    download_directory=".",
)
print(f"Project ID: {response.id}")
print(f"Status: {response.status}")
print(f"Downloaded files: {response.downloaded_paths}")
```

Run this in Bash. It uses your exported `API_TOKEN` or prompts for your key without displaying it. This creates a video, uses credits, and saves the video in the current directory.

```bash
(
  if [ -z "${API_TOKEN:-}" ]; then
    printf 'Magic Hour API key: ' >&2
    IFS= read -rs API_TOKEN
    printf '\n' >&2
  fi
  API_TOKEN="${API_TOKEN:?An API key is required}" python quickstart.py
)
```

### Asynchronous Client Usage

```python
import asyncio
from os import getenv

from magic_hour import AsyncClient


async def main():
    client = AsyncClient(token=getenv("API_TOKEN"))

    response = await client.v1.text_to_video.generate(
        name="Text to Video quickstart",
        model="minimax-h3",
        resolution="480p",
        aspect_ratio="16:9",
        end_seconds=5,
        style={"prompt": "a dog running through a meadow"},
        wait_for_completion=True,
        download_outputs=True,
        download_directory=".",
    )
    print(f"Project ID: {response.id}")
    print(f"Status: {response.status}")
    print(f"Downloaded files: {response.downloaded_paths}")


asyncio.run(main())
```

## Client Functions

Most resources that generate media content support two methods:

- **`generate()`** - A high-level convenience method that handles the entire workflow
- **`create()`** - A low-level method that only initiates the generation process

### Generate Function

The `generate()` function provides a complete end-to-end solution:

- Uploads local file to Magic Hour storage
- Calls the API to start generation
- Automatically polls for completion
- Downloads generated files to your local machine
- Returns both API response data and local file paths

**Additional Parameters:**

- `wait_for_completion` (bool, default True): Whether to wait for the project to complete.
- `download_outputs` (bool, default True): Save completed files locally when `wait_for_completion` is true.
- `download_directory` (str, optional): Directory to save downloaded files (defaults to current directory). Missing directories are created automatically.
- `max_wait_seconds` (float, optional): Maximum seconds to keep polling. See [Bounding Polling](#bounding-polling).

Downloads preserve existing files. If a filename is occupied, the SDK adds a numeric suffix, such as `output_1.png`. Use `downloaded_paths` for the saved filenames. Downloading a completed project again saves another copy.

Run each example in its own file with `API_TOKEN` set. Each call to `generate()` or `create()` starts a project unless you reuse an idempotency key.

```python
from os import environ

from magic_hour import Client

client = Client(token=environ["API_TOKEN"])

# Generate function - handles everything automatically
response = client.v1.ai_image_generator.generate(
    image_count=1,
    style={"prompt": "A beautiful sunset over mountains"},
    name="Sunset Image",
    wait_for_completion=True,       # Wait for status to be complete/error/canceled
    download_outputs=True,          # Download files automatically
    download_directory="./outputs/" # Where to save files
)

# You get both the API response AND downloaded file paths
print(f"Project ID: {response.id}")
print(f"Status: {response.status}")
print(f"Downloaded files: {response.downloaded_paths}")
```

### Create Function

The `create()` function provides granular control:

- Only calls the API to start the generation process
- Returns immediately with a project ID and amount of credits used
- Requires manual status checking and file downloading

```python
from os import environ

from magic_hour import Client

client = Client(token=environ["API_TOKEN"])

# Create function - only starts the process
create_response = client.v1.ai_image_generator.create(
    image_count=1,
    style={"prompt": "A beautiful sunset over mountains"},
    name="Sunset Image"
)

# You get just the project ID and initial response
project_id = create_response.id
print(f"Started project: {project_id}")

# You must handle the rest:
# 1. Poll for completion. We provide a helper function to handle polling for you
result = client.v1.image_projects.check_result(
    id=project_id,
    wait_for_completion=True,
    download_outputs=False,
)
for file in result.downloads or []:
    print(f"Download URL: {file.url}")
```

### Choosing Between Which Function to use

**Use `generate()` when:**

- You want a simple, one-call solution
- You're building a straightforward application
- You don't need custom polling or download logic

**Use `create()` when:**

- You need custom status checking logic
- You're integrating with existing job processing systems
- You want to separate generation initiation from completion handling
- You need fine-grained control over the entire workflow

### Bounding Polling

By default, polling continues until the project is `complete`, `error` or `canceled`. Pass `max_wait_seconds`, or set `MAGIC_HOUR_MAX_WAIT_SECONDS`, to stop polling after that many seconds. The SDK then returns the latest response as is (for example `status="rendering"`), without downloads. The project is not canceled and keeps running, so do not create a new one. Call `client.v1.video_projects.check_result(id=...)` to resume. It bounds the polling loop only; per-request HTTP timeouts are separate. Values not greater than 0 are ignored, and so is a `MAGIC_HOUR_MAX_WAIT_SECONDS` that is not a number.

```python
from os import getenv

from magic_hour import Client

client = Client(token=getenv("API_TOKEN"))

result = client.v1.text_to_video.generate(
    end_seconds=5.0,
    style={"prompt": "a dog running through a meadow"},
    max_wait_seconds=300,
)

if result.status in ("queued", "rendering"):
    result = client.v1.video_projects.check_result(
        id=result.id,
        wait_for_completion=True,
        download_outputs=True,
    )
```

## Idempotent Requests

Project create endpoints accept an `Idempotency-Key` header, so you can safely retry a request without creating or paying for a second project. Repeating a key within 24 hours returns the original project. Keys are shared across your account, so use a new key, such as a UUID, for each project.

Set `IDEMPOTENCY_KEY` to a unique value for this project. Keep the same value if you need to retry this request. Choose one of the two examples below.

```python
from os import environ

from magic_hour import Client

client = Client(token=environ["API_TOKEN"])
project = client.v1.ai_image_generator.create(
    image_count=1,
    style={"prompt": "Cool image"},
    request_options={"additional_headers": {"Idempotency-Key": environ["IDEMPOTENCY_KEY"]}},
)
print(f"Project ID: {project.id}")
```

With `generate()`:

```python
from os import environ

from magic_hour import Client

client = Client(token=environ["API_TOKEN"])
project = client.v1.ai_image_generator.generate(
    image_count=1,
    style={"prompt": "Cool image"},
    request_options={"additional_headers": {"Idempotency-Key": environ["IDEMPOTENCY_KEY"]}},
)
print(f"Project ID: {project.id}")
```

## Webhooks

[Webhooks](https://docs.magichour.ai/integration/webhook) notify your server when a project starts, completes or fails. `webhooks.construct_event` checks that a request was signed with your webhook secret and that its timestamp is within 5 minutes of now, then returns the event with the same typed payload as `video_projects.get`, `image_projects.get` or `audio_projects.get`.

Pass it the raw request body and the request headers. It reads the signature and timestamp headers itself, from `request.headers` in FastAPI, Flask or Django, or from a plain `dict`.

The webhook secret is read from the `MAGIC_HOUR_WEBHOOK_SECRET` environment variable. Pass `secret` to use another one, and `tolerance` to change the 5-minute window, in seconds.

It raises `webhooks.WebhookVerificationError` if the signature or timestamp check fails, `ValueError` if there is no webhook secret, and `pydantic.ValidationError` if the body is not a `video.*`, `image.*` or `audio.*` event known to this SDK version.

The signature covers the raw request body. Read it as bytes or text before parsing JSON.

Install `fastapi` and `uvicorn` alongside `magic-hour`. Save the example as `webhook_server.py` and run `python -m uvicorn webhook_server:app` with `MAGIC_HOUR_WEBHOOK_SECRET` set. The local endpoint logs only the completed project's ID to keep signed download links out of your logs.

```python
from fastapi import FastAPI, HTTPException, Request
from magic_hour import webhooks

app = FastAPI()


@app.post("/webhook")
async def webhook(request: Request):
    try:
        event = webhooks.construct_event(await request.body(), request.headers)
    except webhooks.WebhookVerificationError:
        raise HTTPException(status_code=400)

    if event.type == "video.completed":
        print(event.payload.id)
    return {"success": True}
```

## Module Documentation and Snippets

### [v1.account](magic_hour/resources/v1/account/README.md)

- [list](magic_hour/resources/v1/account/README.md#list) - Get account details

### [v1.account.checkout](magic_hour/resources/v1/account/checkout/README.md)

- [create](magic_hour/resources/v1/account/checkout/README.md#create) - Create checkout

### [v1.ai_clothes_changer](magic_hour/resources/v1/ai_clothes_changer/README.md)

- [create](magic_hour/resources/v1/ai_clothes_changer/README.md#create) - AI Clothes Changer
- [generate](magic_hour/resources/v1/ai_clothes_changer/README.md#generate) - AI Clothes Changer Generate Workflow

### [v1.ai_face_editor](magic_hour/resources/v1/ai_face_editor/README.md)

- [create](magic_hour/resources/v1/ai_face_editor/README.md#create) - AI Face Editor
- [generate](magic_hour/resources/v1/ai_face_editor/README.md#generate) - Ai Face Editor Generate Workflow

### [v1.ai_gif_generator](magic_hour/resources/v1/ai_gif_generator/README.md)

- [create](magic_hour/resources/v1/ai_gif_generator/README.md#create) - AI GIF Generator
- [generate](magic_hour/resources/v1/ai_gif_generator/README.md#generate) - Ai Gif Generator Generate Workflow

### [v1.ai_headshot_generator](magic_hour/resources/v1/ai_headshot_generator/README.md)

- [create](magic_hour/resources/v1/ai_headshot_generator/README.md#create) - AI Headshot Generator
- [generate](magic_hour/resources/v1/ai_headshot_generator/README.md#generate) - Ai Headshot Generator Generate Workflow

### [v1.ai_image_editor](magic_hour/resources/v1/ai_image_editor/README.md)

- [create](magic_hour/resources/v1/ai_image_editor/README.md#create) - AI Image Editor
- [generate](magic_hour/resources/v1/ai_image_editor/README.md#generate) - Ai Image Editor Generate Workflow

### [v1.ai_image_generator](magic_hour/resources/v1/ai_image_generator/README.md)

- [create](magic_hour/resources/v1/ai_image_generator/README.md#create) - AI Image Generator
- [generate](magic_hour/resources/v1/ai_image_generator/README.md#generate) - Ai Image Generator Generate Workflow

### [v1.ai_image_upscaler](magic_hour/resources/v1/ai_image_upscaler/README.md)

- [create](magic_hour/resources/v1/ai_image_upscaler/README.md#create) - AI Image Upscaler
- [generate](magic_hour/resources/v1/ai_image_upscaler/README.md#generate) - Ai Image Upscaler Generate Workflow

### [v1.ai_meme_generator](magic_hour/resources/v1/ai_meme_generator/README.md)

- [create](magic_hour/resources/v1/ai_meme_generator/README.md#create) - AI Meme Generator
- [generate](magic_hour/resources/v1/ai_meme_generator/README.md#generate) - Ai Meme Generator Generate Workflow

### [v1.ai_music_generator](magic_hour/resources/v1/ai_music_generator/README.md)

- [create](magic_hour/resources/v1/ai_music_generator/README.md#create) - AI Music Generator

### [v1.ai_qr_code_generator](magic_hour/resources/v1/ai_qr_code_generator/README.md)

- [create](magic_hour/resources/v1/ai_qr_code_generator/README.md#create) - AI QR Code Generator
- [generate](magic_hour/resources/v1/ai_qr_code_generator/README.md#generate) - Ai Qr Code Generator Generate Workflow

### [v1.ai_talking_photo](magic_hour/resources/v1/ai_talking_photo/README.md)

- [create](magic_hour/resources/v1/ai_talking_photo/README.md#create) - AI Talking Photo
- [generate](magic_hour/resources/v1/ai_talking_photo/README.md#generate) - Ai Talking Photo Generate Workflow

### [v1.ai_ugc_ad](magic_hour/resources/v1/ai_ugc_ad/README.md)

- [create](magic_hour/resources/v1/ai_ugc_ad/README.md#create) - AI UGC Ad Generator

### [v1.ai_video_editor](magic_hour/resources/v1/ai_video_editor/README.md)

- [create](magic_hour/resources/v1/ai_video_editor/README.md#create) - AI Video Editor
- [generate](magic_hour/resources/v1/ai_video_editor/README.md#generate) - AI Video Editor Generate Workflow

### [v1.ai_video_translator](magic_hour/resources/v1/ai_video_translator/README.md)

- [create](magic_hour/resources/v1/ai_video_translator/README.md#create) - AI Video Translator
- [generate](magic_hour/resources/v1/ai_video_translator/README.md#generate) - Generate video translation

### [v1.ai_video_upscaler](magic_hour/resources/v1/ai_video_upscaler/README.md)

- [create](magic_hour/resources/v1/ai_video_upscaler/README.md#create) - AI Video Upscaler

### [v1.ai_voice_cloner](magic_hour/resources/v1/ai_voice_cloner/README.md)

- [create](magic_hour/resources/v1/ai_voice_cloner/README.md#create) - AI Voice Cloner

### [v1.ai_voice_generator](magic_hour/resources/v1/ai_voice_generator/README.md)

- [create](magic_hour/resources/v1/ai_voice_generator/README.md#create) - AI Voice Generator
- [generate](magic_hour/resources/v1/ai_voice_generator/README.md#generate) - Ai Voice Generator Generate Workflow

### [v1.animation](magic_hour/resources/v1/animation/README.md)

- [create](magic_hour/resources/v1/animation/README.md#create) - Animation
- [generate](magic_hour/resources/v1/animation/README.md#generate) - Animation Generate Workflow

### [v1.audio_projects](magic_hour/resources/v1/audio_projects/README.md)

- [check-result](magic_hour/resources/v1/audio_projects/README.md#check-result) - Check results
- [delete](magic_hour/resources/v1/audio_projects/README.md#delete) - Delete audio
- [get](magic_hour/resources/v1/audio_projects/README.md#get) - Get audio details

### [v1.audio_to_video](magic_hour/resources/v1/audio_to_video/README.md)

- [create](magic_hour/resources/v1/audio_to_video/README.md#create) - Audio-to-Video
- [generate](magic_hour/resources/v1/audio_to_video/README.md#generate) - Audio To Video Generate Workflow

### [v1.auto_subtitle_generator](magic_hour/resources/v1/auto_subtitle_generator/README.md)

- [create](magic_hour/resources/v1/auto_subtitle_generator/README.md#create) - Auto Subtitle Generator
- [generate](magic_hour/resources/v1/auto_subtitle_generator/README.md#generate) - Auto Subtitle Generator Generate Workflow

### [v1.body_swap](magic_hour/resources/v1/body_swap/README.md)

- [create](magic_hour/resources/v1/body_swap/README.md#create) - Body Swap
- [generate](magic_hour/resources/v1/body_swap/README.md#generate) - Body Swap Generate Workflow

### [v1.character_replace](magic_hour/resources/v1/character_replace/README.md)

- [create](magic_hour/resources/v1/character_replace/README.md#create) - Character Replace
- [generate](magic_hour/resources/v1/character_replace/README.md#generate) - Character Replace Generate Workflow

### [v1.estimate.audio](magic_hour/resources/v1/estimate/audio/README.md)

- [list](magic_hour/resources/v1/estimate/audio/README.md#list) - Estimate audio credits

### [v1.estimate.image](magic_hour/resources/v1/estimate/image/README.md)

- [list](magic_hour/resources/v1/estimate/image/README.md#list) - Estimate image credits

### [v1.estimate.video](magic_hour/resources/v1/estimate/video/README.md)

- [list](magic_hour/resources/v1/estimate/video/README.md#list) - Estimate video credits

### [v1.face_detection](magic_hour/resources/v1/face_detection/README.md)

- [create](magic_hour/resources/v1/face_detection/README.md#create) - Face Detection
- [generate](magic_hour/resources/v1/face_detection/README.md#generate) - Face Detection Generate Workflow
- [get](magic_hour/resources/v1/face_detection/README.md#get) - Get face detection details

### [v1.face_swap](magic_hour/resources/v1/face_swap/README.md)

- [create](magic_hour/resources/v1/face_swap/README.md#create) - Face Swap Video
- [generate](magic_hour/resources/v1/face_swap/README.md#generate) - Face Swap Generate Workflow

### [v1.face_swap_photo](magic_hour/resources/v1/face_swap_photo/README.md)

- [create](magic_hour/resources/v1/face_swap_photo/README.md#create) - Face Swap Photo
- [generate](magic_hour/resources/v1/face_swap_photo/README.md#generate) - Face Swap Photo Generate Workflow

### [v1.files](magic_hour/resources/v1/files/README.md)

- [upload-file](magic_hour/resources/v1/files/README.md#upload-file) - Upload File

### [v1.files.upload_urls](magic_hour/resources/v1/files/upload_urls/README.md)

- [create](magic_hour/resources/v1/files/upload_urls/README.md#create) - Generate asset upload urls

### [v1.head_swap](magic_hour/resources/v1/head_swap/README.md)

- [create](magic_hour/resources/v1/head_swap/README.md#create) - Head Swap
- [generate](magic_hour/resources/v1/head_swap/README.md#generate) - Head Swap Generate Workflow

### [v1.image_background_remover](magic_hour/resources/v1/image_background_remover/README.md)

- [create](magic_hour/resources/v1/image_background_remover/README.md#create) - Image Background Remover
- [generate](magic_hour/resources/v1/image_background_remover/README.md#generate) - Image Background Remover Generate Workflow

### [v1.image_projects](magic_hour/resources/v1/image_projects/README.md)

- [check-result](magic_hour/resources/v1/image_projects/README.md#check-result) - Check results
- [delete](magic_hour/resources/v1/image_projects/README.md#delete) - Delete image
- [get](magic_hour/resources/v1/image_projects/README.md#get) - Get image details

### [v1.image_to_video](magic_hour/resources/v1/image_to_video/README.md)

- [create](magic_hour/resources/v1/image_to_video/README.md#create) - Image-to-Video
- [generate](magic_hour/resources/v1/image_to_video/README.md#generate) - Image To Video Generate Workflow

### [v1.lip_sync](magic_hour/resources/v1/lip_sync/README.md)

- [create](magic_hour/resources/v1/lip_sync/README.md#create) - Lip Sync
- [generate](magic_hour/resources/v1/lip_sync/README.md#generate) - Lip Sync Generate Workflow

### [v1.photo_colorizer](magic_hour/resources/v1/photo_colorizer/README.md)

- [create](magic_hour/resources/v1/photo_colorizer/README.md#create) - Photo Colorizer
- [generate](magic_hour/resources/v1/photo_colorizer/README.md#generate) - Photo Colorizer Generate Workflow

### [v1.saved_items](magic_hour/resources/v1/saved_items/README.md)

- [list](magic_hour/resources/v1/saved_items/README.md#list) - List saved items

### [v1.text_to_video](magic_hour/resources/v1/text_to_video/README.md)

- [create](magic_hour/resources/v1/text_to_video/README.md#create) - Text-to-Video
- [generate](magic_hour/resources/v1/text_to_video/README.md#generate) - Text To Video Generate Workflow

### [v1.video_import](magic_hour/resources/v1/video_import/README.md)

- [create](magic_hour/resources/v1/video_import/README.md#create) - Import Video

### [v1.video_projects](magic_hour/resources/v1/video_projects/README.md)

- [check-result](magic_hour/resources/v1/video_projects/README.md#check-result) - Check results
- [delete](magic_hour/resources/v1/video_projects/README.md#delete) - Delete video
- [get](magic_hour/resources/v1/video_projects/README.md#get) - Get video details
- [list](magic_hour/resources/v1/video_projects/README.md#list) - List video projects

### [v1.video_to_video](magic_hour/resources/v1/video_to_video/README.md)

- [create](magic_hour/resources/v1/video_to_video/README.md#create) - Video-to-Video
- [generate](magic_hour/resources/v1/video_to_video/README.md#generate) - Video To Video Generate Workflow

### [v1.voices](magic_hour/resources/v1/voices/README.md)

- [list](magic_hour/resources/v1/voices/README.md#list) - List voices

<!-- MODULE DOCS END -->
