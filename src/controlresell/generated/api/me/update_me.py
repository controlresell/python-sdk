from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.me import Me
from ...models.me_update_request import MeUpdateRequest
from ...types import Response


def _get_kwargs(
    *,
    body: MeUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/public/v1/me",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Me:
    if response.status_code == 200:
        response_200 = Me.from_dict(response.json())

        return response_200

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

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    response_default = ErrorResponse.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | Me]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MeUpdateRequest,
) -> Response[ErrorResponse | Me]:
    """Change the seller's username or language

     Changes the seller's username (the pseudonym the app shows in its rankings) or the language of their
    account (the one their notifications and e-mails are written in), as the app's Settings change them.
    A field left out keeps its value; neither can be cleared. The username is 3 to 12 letters without
    accent, digits, `-` or `_` (`users_username_invalid` otherwise); the language one of de, en, es, fr,
    it, nl, pl, pt (`users_language_invalid` otherwise); nothing is written then. An app where the
    seller picked a language by hand keeps showing that one. Requires `items:write`.

    Args:
        body (MeUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Me]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: MeUpdateRequest,
) -> ErrorResponse | Me | None:
    """Change the seller's username or language

     Changes the seller's username (the pseudonym the app shows in its rankings) or the language of their
    account (the one their notifications and e-mails are written in), as the app's Settings change them.
    A field left out keeps its value; neither can be cleared. The username is 3 to 12 letters without
    accent, digits, `-` or `_` (`users_username_invalid` otherwise); the language one of de, en, es, fr,
    it, nl, pl, pt (`users_language_invalid` otherwise); nothing is written then. An app where the
    seller picked a language by hand keeps showing that one. Requires `items:write`.

    Args:
        body (MeUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Me
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MeUpdateRequest,
) -> Response[ErrorResponse | Me]:
    """Change the seller's username or language

     Changes the seller's username (the pseudonym the app shows in its rankings) or the language of their
    account (the one their notifications and e-mails are written in), as the app's Settings change them.
    A field left out keeps its value; neither can be cleared. The username is 3 to 12 letters without
    accent, digits, `-` or `_` (`users_username_invalid` otherwise); the language one of de, en, es, fr,
    it, nl, pl, pt (`users_language_invalid` otherwise); nothing is written then. An app where the
    seller picked a language by hand keeps showing that one. Requires `items:write`.

    Args:
        body (MeUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Me]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MeUpdateRequest,
) -> ErrorResponse | Me | None:
    """Change the seller's username or language

     Changes the seller's username (the pseudonym the app shows in its rankings) or the language of their
    account (the one their notifications and e-mails are written in), as the app's Settings change them.
    A field left out keeps its value; neither can be cleared. The username is 3 to 12 letters without
    accent, digits, `-` or `_` (`users_username_invalid` otherwise); the language one of de, en, es, fr,
    it, nl, pl, pt (`users_language_invalid` otherwise); nothing is written then. An app where the
    seller picked a language by hand keeps showing that one. Requires `items:write`.

    Args:
        body (MeUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Me
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
