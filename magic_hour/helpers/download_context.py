from contextlib import contextmanager
from typing import Iterator


@contextmanager
def preserve_download_project_id(project_id: str) -> Iterator[None]:
    """Attach the completed project ID to the original download exception."""
    try:
        yield
    except Exception as error:
        error.__dict__["project_id"] = project_id
        raise
