# v1.estimate.audio

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script.

### Estimate audio credits <a name="list"></a>

Get the credits an audio create request charges. Pass `tool` and the required field for that tool. For `ai-voice-generator` and `ai-voice-cloner`, pass `character_count` (1 to 10,000). For `ai-music-generator`, pass `duration` in seconds (15 to 300). Does not create a project or spend credits. It prices the fields passed here. It does not check your plan, your balance or the rest of the create request.

**API Endpoint**: `GET /v1/estimate/audio`

#### Parameters

| Parameter         | Required | Description                                                                                                            | Example                |
| ----------------- | :------: | ---------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| `tool`            |    ✓     | The create endpoint to price, named by its path. For example `ai-voice-generator` for `POST /v1/ai-voice-generator`.   | `"ai-voice-generator"` |
| `character_count` |    ✗     | The number of characters in the `style.prompt` of the create request. Used by `ai-voice-generator`, `ai-voice-cloner`. | `120`                  |
| `duration`        |    ✗     | The `duration` of the create request. Used by `ai-music-generator`.                                                    | `123`                  |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.estimate.audio.list(tool="ai-voice-generator", character_count=120)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.estimate.audio.list(
    tool="ai-voice-generator", character_count=120
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1EstimateAudioListResponse](/magic_hour/types/models/v1_estimate_audio_list_response.py)

##### Example

```python
{"estimated_credits": 150}
```
