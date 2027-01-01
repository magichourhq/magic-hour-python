# v1.ai_voice_cloner

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. For `create`, use file paths returned by uploads to the same account.

### AI Voice Cloner <a name="create"></a>

Clone a voice from an audio sample and generate speech.

- Each character costs 0.1 credits.
- The cost is rounded up to the nearest whole number

**API Endpoint**: `POST /v1/ai-voice-cloner`

#### Parameters

| Parameter            | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Example                                                                               |
| -------------------- | :------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `assets`             |    ✓     | Provide the assets for voice cloning.                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | `{"audio_file_path": "api-assets/id/1234.mp3"}`                                       |
| `└─ audio_file_path` |    ✓     | The audio used to clone the voice. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/1234.mp3"`                                                            |
| `style`              |    ✓     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | `{"language": "spanish", "prompt": "Hello, this is my cloned voice.", "speed": 1.15}` |
| `└─ language`        |    ✗     | Spoken language. Use a canonical lowercase language name, or auto to detect the language from the text. Defaults to auto.                                                                                                                                                                                                                                                                                                                                                                                   | `"spanish"`                                                                           |
| `└─ prompt`          |    ✓     | Text used to generate speech from the cloned voice. The character limit is 10000 characters.                                                                                                                                                                                                                                                                                                                                                                                                                | `"Hello, this is my cloned voice."`                                                   |
| `└─ speed`           |    ✗     | Speech speed multiplier, from 0.75 to 1.30 inclusive. Defaults to 1 (normal speed).                                                                                                                                                                                                                                                                                                                                                                                                                         | `1.15`                                                                                |
| `name`               |    ✗     | Give your audio a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                      | `"My Voice Cloner audio"`                                                             |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.ai_voice_cloner.create(
    assets={"audio_file_path": "api-assets/id/1234.mp3"},
    style={
        "language": "spanish",
        "prompt": "Hello, this is my cloned voice.",
        "speed": 1.15,
    },
    name="My Voice Cloner audio",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.ai_voice_cloner.create(
    assets={"audio_file_path": "api-assets/id/1234.mp3"},
    style={
        "language": "spanish",
        "prompt": "Hello, this is my cloned voice.",
        "speed": 1.15,
    },
    name="My Voice Cloner audio",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1AiVoiceClonerCreateResponse](/magic_hour/types/models/v1_ai_voice_cloner_create_response.py)

##### Example

```python
{"credits_charged": 1, "id": "cuid-example"}
```
