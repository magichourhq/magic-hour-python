import httpx
import typing

from magic_hour.environment import Environment, _get_base_url
from magic_hour.resources.v1 import AsyncV1Client, V1Client
from make_api_request import (
    AsyncBaseClient,
    AuthBearer,
    BaseClient,
    RequestOptions,
    SyncBaseClient,
)
from make_api_request.base_client import RequestConfig


class _RequestSource(BaseClient):
    httpx_client: typing.Union[httpx.Client, httpx.AsyncClient]

    def _apply_headers(
        self,
        *,
        cfg: RequestConfig,
        opts: RequestOptions,
        content_type: typing.Optional[str] = None,
        explicit_headers: typing.Optional[typing.Dict[str, str]] = None,
    ) -> RequestConfig:
        cfg = super()._apply_headers(
            cfg=cfg,
            opts=opts,
            content_type=content_type,
            explicit_headers=explicit_headers,
        )
        name = "X-MagicHour-Source"
        headers = cfg.setdefault("headers", {})
        if name not in self.httpx_client.headers and not any(
            key.lower() == name.lower() for key in headers
        ):
            headers[name] = "sdk-python"
        return cfg


class _SyncClient(_RequestSource, SyncBaseClient):
    pass


class _AsyncClient(_RequestSource, AsyncBaseClient):
    pass


class Client:
    def __init__(
        self,
        *,
        timeout: typing.Optional[float] = 60,
        httpx_client: typing.Optional[httpx.Client] = None,
        base_url: typing.Optional[str] = None,
        environment: Environment = Environment.ENVIRONMENT,
        token: typing.Optional[str] = None,
    ):
        """Initialize root client"""
        self._base_client = _SyncClient(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            httpx_client=(
                httpx.Client(timeout=timeout) if httpx_client is None else httpx_client
            ),
            auths={"bearerAuth": AuthBearer(token=token)},
        )

        self.v1 = V1Client(base_client=self._base_client)


class AsyncClient:
    def __init__(
        self,
        *,
        timeout: typing.Optional[float] = 60,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        base_url: typing.Optional[str] = None,
        environment: Environment = Environment.ENVIRONMENT,
        token: typing.Optional[str] = None,
    ):
        """Initialize root client"""
        self._base_client = _AsyncClient(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            httpx_client=(
                httpx.AsyncClient(timeout=timeout)
                if httpx_client is None
                else httpx_client
            ),
            auths={"bearerAuth": AuthBearer(token=token)},
        )

        self.v1 = AsyncV1Client(base_client=self._base_client)
