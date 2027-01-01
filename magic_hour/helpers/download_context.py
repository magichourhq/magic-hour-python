from contextlib import contextmanager, suppress
from typing import Iterator


@contextmanager
def preserve_download_project_id(project_id: str) -> Iterator[None]:
    """Attach the completed project ID to the original download exception."""
    try:
        yield
    except Exception as error:
        # A custom exception may reject metadata. Preserve the original failure.
        with suppress(Exception):
            error.__dict__["project_id"] = project_id
        raise
