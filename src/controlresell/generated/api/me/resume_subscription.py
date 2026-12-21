from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.subscription import Subscription
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/public/v1/subscription/pause",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Subscription:
    if response.status_code == 200:
        response_200 = Subscription.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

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
) -> Response[ErrorResponse | Subscription]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | Subscription]:
    """End the pause, or cancel it before it starts

     Ends the pause of the seller's subscription, as the app does: a pause that has not started yet is
    cancelled (« Annuler la pause »), nothing is billed; a running pause ends now (« Reprendre
    maintenant »): **a new cycle starts today and is billed in full today**, and the marketplace
    accounts are reconnected by the seller. Refused while a cancellation made during the pause stands
    (409 `subscriptions_resume_not_allowed`: withdraw it first). Without a pause, nothing changes. The
    answer is the subscription as `GET /subscription` reads it after the change. Requires
    `subscription:write`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Subscription]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | Subscription | None:
    """End the pause, or cancel it before it starts

     Ends the pause of the seller's subscription, as the app does: a pause that has not started yet is
    cancelled (« Annuler la pause »), nothing is billed; a running pause ends now (« Reprendre
    maintenant »): **a new cycle starts today and is billed in full today**, and the marketplace
    accounts are reconnected by the seller. Refused while a cancellation made during the pause stands
    (409 `subscriptions_resume_not_allowed`: withdraw it first). Without a pause, nothing changes. The
    answer is the subscription as `GET /subscription` reads it after the change. Requires
    `subscription:write`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Subscription
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | Subscription]:
    """End the pause, or cancel it before it starts

     Ends the pause of the seller's subscription, as the app does: a pause that has not started yet is
    cancelled (« Annuler la pause »), nothing is billed; a running pause ends now (« Reprendre
    maintenant »): **a new cycle starts today and is billed in full today**, and the marketplace
    accounts are reconnected by the seller. Refused while a cancellation made during the pause stands
    (409 `subscriptions_resume_not_allowed`: withdraw it first). Without a pause, nothing changes. The
    answer is the subscription as `GET /subscription` reads it after the change. Requires
    `subscription:write`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Subscription]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | Subscription | None:
    """End the pause, or cancel it before it starts

     Ends the pause of the seller's subscription, as the app does: a pause that has not started yet is
    cancelled (« Annuler la pause »), nothing is billed; a running pause ends now (« Reprendre
    maintenant »): **a new cycle starts today and is billed in full today**, and the marketplace
    accounts are reconnected by the seller. Refused while a cancellation made during the pause stands
    (409 `subscriptions_resume_not_allowed`: withdraw it first). Without a pause, nothing changes. The
    answer is the subscription as `GET /subscription` reads it after the change. Requires
    `subscription:write`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Subscription
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
