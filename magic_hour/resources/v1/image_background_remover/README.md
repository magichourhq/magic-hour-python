# v1.image_background_remover

## Module Functions

Set `API_TOKEN` to your Magic Hour API key. The examples put the subject of a public portrait on a beach background.

<!-- CUSTOM DOCS START -->

### Image Background Remover Generate Workflow <a name="generate"></a>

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
res = client.v1.image_background_remover.generate(
    assets={
        "background_image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/z-image-turbo/beach-aerial.jpg",
        "image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/flux-2-klein/street-portrait.jpg",
    },
    name="My Background Remover image",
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
request = client.v1.image_background_remover.generate(
    assets={
        "background_image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/z-image-turbo/beach-aerial.jpg",
        "image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/flux-2-klein/street-portrait.jpg",
    },
    name="My Background Remover image",
    wait_for_completion=True,
    download_outputs=True,
    download_directory="."
)
res = asyncio.run(request)
```

<!-- CUSTOM DOCS END -->

### Image Background Remover <a name="create"></a>

Remove background from image. Each image costs 5 credits.

**API Endpoint**: `POST /v1/image-background-remover`

#### Parameters

| Parameter                       | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Example                                                                                                 |
| ------------------------------- | :------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| `assets`                        |    ✓     | Provide the assets for background removal                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | `{"background_image_file_path": "api-assets/id/1234.png", "image_file_path": "api-assets/id/1234.png"}` |
| `└─ background_image_file_path` |    ✗     | The image used as the new background for the image_file_path. This image will be resized to match the image in image_file_path. Please make sure the resolution between the images are similar. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account. | `"api-assets/id/1234.png"`                                                                              |
| `└─ image_file_path`            |    ✓     | The image to remove the background. Use one of these [input file options](https://docs.magichour.ai/integration/inputs-and-outputs#input-files). - A direct file URL. The URL path must end in a supported extension. Keep any signed query parameters. - The `file_path` from a [completed upload](https://docs.magichour.ai/integration/inputs-and-outputs#upload-process) or a compatible [saved asset](https://docs.magichour.ai/integration/inputs-and-outputs#reuse-saved-assets) on the same account.                                                                                                                                                             | `"api-assets/id/1234.png"`                                                                              |
| `name`                          |    ✗     | Give your image a custom name for easy identification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | `"My Background Remover image"`                                                                         |

#### Synchronous Client

```python
from magic_hour import Client
from os import getenv

client = Client(token=getenv("API_TOKEN"))
res = client.v1.image_background_remover.create(
    assets={
        "background_image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/z-image-turbo/beach-aerial.jpg",
        "image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/flux-2-klein/street-portrait.jpg",
    },
    name="My Background Remover image",
)
```

#### Asynchronous Client

```python
import asyncio
from magic_hour import AsyncClient
from os import getenv

client = AsyncClient(token=getenv("API_TOKEN"))
request = client.v1.image_background_remover.create(
    assets={
        "background_image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/z-image-turbo/beach-aerial.jpg",
        "image_file_path": "https://d28dkohlqf5vwj.cloudfront.net/models/flux-2-klein/street-portrait.jpg",
    },
    name="My Background Remover image",
)
res = asyncio.run(request)
```

#### Response

##### Type

[V1ImageBackgroundRemoverCreateResponse](/magic_hour/types/models/v1_image_background_remover_create_response.py)

##### Example

```python
{"credits_charged": 5, "frame_cost": 123, "id": "cuid-example"}
```
