# v1.video_projects

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. Run each example as a separate Python script. Replace `cuid-example` with your project ID. Only run `delete` for a project you want to remove.

<!-- CUSTOM DOCS START -->

### Check results <a name="check-result"></a>

Poll the details API to check on the status of the rendering. Optionally can also download the output

#### Parameters

| Parameter             | Required | Description                                                                                          | Example          |
| --------------------- | :------: | ---------------------------------------------------------------------------------------------------- | ---------------- |
| `id`                  |    ✓     | Unique ID of the video project. This value is returned by all of the POST APIs that create an video. | `"cuid-example"` |
| `wait_for_completion` |    ✗     | Whether to wait for the project to complete.                                                         | `True`           |
| `download_outputs`    |    ✗     | Whether to download the generated files                                                              | `True`           |
| `download_directory`  |    ✗     | Directory to save downloaded files (defaults to current directory)                                   | `"./outputs"`    |
| `max_wait_seconds`    |    ✗     | Maximum seconds to keep polling. When it elapses, the latest response is returned.                   | `300`            |

See [Bounding Polling](../../../../README.md#bounding-polling) for what happens when it elapses.

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_projects.check_result(
  id="cuid-example",
  wait_for_completion=True,
  download_outputs=True,
  download_directory=".",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.video_projects.check_result(
  id="cuid-example",
  wait_for_completion=True,
  download_outputs=True,
  download_directory=".",
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Delete video <a name="delete"></a>

Delete the video project. This can’t be undone. A 204 confirms project deletion only. For completed projects, Magic Hour also attempts to remove output files.

**API Endpoint**: `DELETE /v1/video-projects/{id}`

#### Parameters

| Parameter | Required | Description                                                                                         | Example          |
| --------- | :------: | --------------------------------------------------------------------------------------------------- | ---------------- |
| `id`      |    ✓     | Unique ID of the video project. This value is returned by all of the POST APIs that create a video. | `"cuid-example"` |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_projects.delete(id="cuid-example")
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.video_projects.delete(id="cuid-example")
res = asyncio.run(request)
```

### List video projects <a name="list"></a>

Returns the authenticated account's video projects, newest first. Deleted videos are not included. Filter by status, for example `complete` for finished videos. To get download URLs, pass a project's `id` to Get video details. To fetch the next page, pass the response's next_cursor as cursor.

**API Endpoint**: `GET /v1/video-projects`

#### Parameters

| Parameter | Required | Description                                                        | Example      |
| --------- | :------: | ------------------------------------------------------------------ | ------------ |
| `cursor`  |    ✗     | Opaque pagination cursor from the previous response's next_cursor. | `"string"`   |
| `limit`   |    ✗     | Maximum number of videos to return. Defaults to 20.                | `20`         |
| `status`  |    ✗     | Only return videos with this status.                               | `"complete"` |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_projects.list(limit=20, status="complete")
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.video_projects.list(limit=20, status="complete")
res = asyncio.run(request)
```

#### Response

##### Type

[V1VideoProjectsListResponse](/magic_hour/types/models/v1_video_projects_list_response.py)

##### Example

```python
{"items": [{"created_at": "1970-01-01T00:00:00", "id": "cuid-example", "name": "Example Name", "status": "complete", "type_": "FACE_SWAP"}], "next_cursor": "string"}
```

### Get video details <a name="get"></a>

Check the progress of a video project. The `downloads` field is populated after a successful render.

**Statuses**

- `queued` — waiting to start
- `rendering` — in progress
- `complete` — ready; see `downloads`
- `error` — a failure occurred (see `error`)
- `canceled` — user canceled
- `draft` — not used

**API Endpoint**: `GET /v1/video-projects/{id}`

#### Parameters

| Parameter | Required | Description                                                                                         | Example          |
| --------- | :------: | --------------------------------------------------------------------------------------------------- | ---------------- |
| `id`      |    ✓     | Unique ID of the video project. This value is returned by all of the POST APIs that create a video. | `"cuid-example"` |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.video_projects.get(id="cuid-example")
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.video_projects.get(id="cuid-example")
res = asyncio.run(request)
```

#### Response

##### Type

[V1VideoProjectsGetResponse](/magic_hour/types/models/v1_video_projects_get_response.py)

##### Example

```python
{"created_at": "1970-01-01T00:00:00", "credits_charged": 450, "download": {"expires_at": "2099-01-01T00:00:00.000Z", "url": "https://d28dkohlqf5vwj.cloudfront.net/api-assets/examples/face-swap-compressed.mp4"}, "downloads": [{"expires_at": "2099-01-01T00:00:00.000Z", "url": "https://d28dkohlqf5vwj.cloudfront.net/api-assets/examples/face-swap-compressed.mp4"}], "enabled": True, "end_seconds": 5.0, "error": {"code": "no_source_face", "message": "Please use an image with a detectable face"}, "fps": 30.0, "height": 674, "id": "cuid-example", "name": "Example Name", "start_seconds": 0.0, "status": "complete", "total_frame_cost": 123, "type_": "FACE_SWAP", "width": 1200}
```
