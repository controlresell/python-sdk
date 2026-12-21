from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.goals import Goals
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/goals",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Goals:
    if response.status_code == 200:
        response_200 = Goals.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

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
) -> Response[ErrorResponse | Goals]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | Goals]:
    """Read the seller's goals

     The seller's goals, as Settings › My goals shows them in the app. A goal is `null` until set, never
    a zero: `monthlyRevenue`, the revenue to reach each calendar month, an amount in `EUR` from 1 to
    1,000,000; `dailyPublications`, the publications to reach each day, a whole number from 1 to 500.
    They only change what the app's goal widgets show: nothing is published or sent. Open to every API
    key, whatever its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Goals]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | Goals | None:
    """Read the seller's goals

     The seller's goals, as Settings › My goals shows them in the app. A goal is `null` until set, never
    a zero: `monthlyRevenue`, the revenue to reach each calendar month, an amount in `EUR` from 1 to
    1,000,000; `dailyPublications`, the publications to reach each day, a whole number from 1 to 500.
    They only change what the app's goal widgets show: nothing is published or sent. Open to every API
    key, whatever its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Goals
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | Goals]:
    """Read the seller's goals

     The seller's goals, as Settings › My goals shows them in the app. A goal is `null` until set, never
    a zero: `monthlyRevenue`, the revenue to reach each calendar month, an amount in `EUR` from 1 to
    1,000,000; `dailyPublications`, the publications to reach each day, a whole number from 1 to 500.
    They only change what the app's goal widgets show: nothing is published or sent. Open to every API
    key, whatever its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Goals]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | Goals | None:
    """Read the seller's goals

     The seller's goals, as Settings › My goals shows them in the app. A goal is `null` until set, never
    a zero: `monthlyRevenue`, the revenue to reach each calendar month, an amount in `EUR` from 1 to
    1,000,000; `dailyPublications`, the publications to reach each day, a whole number from 1 to 500.
    They only change what the app's goal widgets show: nothing is published or sent. Open to every API
    key, whatever its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Goals
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
