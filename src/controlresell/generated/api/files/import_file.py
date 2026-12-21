from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.file import File
from ...models.file_import_request import FileImportRequest
from ...types import Response


def _get_kwargs(
    *,
    body: FileImportRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/files/import",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | File:
    if response.status_code == 201:
        response_201 = File.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    response_default = ErrorResponse.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FileImportRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | File]:
    """Import a photo from a web address

     Stores in the seller's library a photo read from a public web address, for a program or an assistant
    that cannot send the bytes itself (`POST /files` then a `PUT`). The address is `https`, and public:
    an address of a private or internal network, credentials in it, or a redirection to such an address
    are refused; 3 redirections at most are followed, each checked again. One import at a time per
    seller: another one waits its turn, within the same 20 seconds. The photo is read in 20 seconds at
    most, 20 MiB at most, and must be a JPEG, PNG, WebP, HEIC or HEIF image by its bytes (the server's
    `Content-Type` is not trusted). The answer is the file, `CONFIRMED`: put its `id` in `photoIds` of
    `POST /items`, `PATCH /items/{id}` or `POST /items/analysis`. `filename` names it (1 to 255
    characters); without it, the last segment of the address does. The extension is the image's type's.
    Use only an address the seller gave for this purpose. Requires `items:write` and an `Idempotency-
    Key`.

    Args:
        idempotency_key (str):
        body (FileImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | File]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: FileImportRequest,
    idempotency_key: str,
) -> ErrorResponse | File | None:
    """Import a photo from a web address

     Stores in the seller's library a photo read from a public web address, for a program or an assistant
    that cannot send the bytes itself (`POST /files` then a `PUT`). The address is `https`, and public:
    an address of a private or internal network, credentials in it, or a redirection to such an address
    are refused; 3 redirections at most are followed, each checked again. One import at a time per
    seller: another one waits its turn, within the same 20 seconds. The photo is read in 20 seconds at
    most, 20 MiB at most, and must be a JPEG, PNG, WebP, HEIC or HEIF image by its bytes (the server's
    `Content-Type` is not trusted). The answer is the file, `CONFIRMED`: put its `id` in `photoIds` of
    `POST /items`, `PATCH /items/{id}` or `POST /items/analysis`. `filename` names it (1 to 255
    characters); without it, the last segment of the address does. The extension is the image's type's.
    Use only an address the seller gave for this purpose. Requires `items:write` and an `Idempotency-
    Key`.

    Args:
        idempotency_key (str):
        body (FileImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | File
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: FileImportRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | File]:
    """Import a photo from a web address

     Stores in the seller's library a photo read from a public web address, for a program or an assistant
    that cannot send the bytes itself (`POST /files` then a `PUT`). The address is `https`, and public:
    an address of a private or internal network, credentials in it, or a redirection to such an address
    are refused; 3 redirections at most are followed, each checked again. One import at a time per
    seller: another one waits its turn, within the same 20 seconds. The photo is read in 20 seconds at
    most, 20 MiB at most, and must be a JPEG, PNG, WebP, HEIC or HEIF image by its bytes (the server's
    `Content-Type` is not trusted). The answer is the file, `CONFIRMED`: put its `id` in `photoIds` of
    `POST /items`, `PATCH /items/{id}` or `POST /items/analysis`. `filename` names it (1 to 255
    characters); without it, the last segment of the address does. The extension is the image's type's.
    Use only an address the seller gave for this purpose. Requires `items:write` and an `Idempotency-
    Key`.

    Args:
        idempotency_key (str):
        body (FileImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | File]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: FileImportRequest,
    idempotency_key: str,
) -> ErrorResponse | File | None:
    """Import a photo from a web address

     Stores in the seller's library a photo read from a public web address, for a program or an assistant
    that cannot send the bytes itself (`POST /files` then a `PUT`). The address is `https`, and public:
    an address of a private or internal network, credentials in it, or a redirection to such an address
    are refused; 3 redirections at most are followed, each checked again. One import at a time per
    seller: another one waits its turn, within the same 20 seconds. The photo is read in 20 seconds at
    most, 20 MiB at most, and must be a JPEG, PNG, WebP, HEIC or HEIF image by its bytes (the server's
    `Content-Type` is not trusted). The answer is the file, `CONFIRMED`: put its `id` in `photoIds` of
    `POST /items`, `PATCH /items/{id}` or `POST /items/analysis`. `filename` names it (1 to 255
    characters); without it, the last segment of the address does. The extension is the image's type's.
    Use only an address the seller gave for this purpose. Requires `items:write` and an `Idempotency-
    Key`.

    Args:
        idempotency_key (str):
        body (FileImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | File
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
