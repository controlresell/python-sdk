from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.shipping_extension import ShippingExtension
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/conversations/{id}/shipping-extension".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ShippingExtension:
    if response.status_code == 200:
        response_200 = ShippingExtension.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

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
) -> Response[ErrorResponse | ShippingExtension]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ShippingExtension]:
    """Read the shipping-deadline extension of a conversation's sale

     Where the extension of the shipping deadline of the sale in one of the seller's conversations
    stands, as the conversation's « Prolonger le délai d'envoi » button of the app reads it. A
    conversation with several sales to ship is about the oldest one that can still be asked for. On
    Vinted, a sale still to ship can receive ONE request for more time to ship, ever: Vinted asks the
    buyer to accept up to 5 more business days (the longest option it offers), and a buyer who refuses
    leaves the deadline unchanged. The state comes from ControlResell's data only (Vinted is not read):
    `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days ago, never asked for: `orderId`
    can be asked now), `IN_PROGRESS` (sent, Vinted has not answered yet), `REQUESTED` (the buyer still
    has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for this sale: nothing was sent),
    `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14 days, an account not connected or
    not on Vinted, or a request that kept failing). Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ShippingExtension]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | ShippingExtension | None:
    """Read the shipping-deadline extension of a conversation's sale

     Where the extension of the shipping deadline of the sale in one of the seller's conversations
    stands, as the conversation's « Prolonger le délai d'envoi » button of the app reads it. A
    conversation with several sales to ship is about the oldest one that can still be asked for. On
    Vinted, a sale still to ship can receive ONE request for more time to ship, ever: Vinted asks the
    buyer to accept up to 5 more business days (the longest option it offers), and a buyer who refuses
    leaves the deadline unchanged. The state comes from ControlResell's data only (Vinted is not read):
    `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days ago, never asked for: `orderId`
    can be asked now), `IN_PROGRESS` (sent, Vinted has not answered yet), `REQUESTED` (the buyer still
    has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for this sale: nothing was sent),
    `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14 days, an account not connected or
    not on Vinted, or a request that kept failing). Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ShippingExtension
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ShippingExtension]:
    """Read the shipping-deadline extension of a conversation's sale

     Where the extension of the shipping deadline of the sale in one of the seller's conversations
    stands, as the conversation's « Prolonger le délai d'envoi » button of the app reads it. A
    conversation with several sales to ship is about the oldest one that can still be asked for. On
    Vinted, a sale still to ship can receive ONE request for more time to ship, ever: Vinted asks the
    buyer to accept up to 5 more business days (the longest option it offers), and a buyer who refuses
    leaves the deadline unchanged. The state comes from ControlResell's data only (Vinted is not read):
    `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days ago, never asked for: `orderId`
    can be asked now), `IN_PROGRESS` (sent, Vinted has not answered yet), `REQUESTED` (the buyer still
    has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for this sale: nothing was sent),
    `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14 days, an account not connected or
    not on Vinted, or a request that kept failing). Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ShippingExtension]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | ShippingExtension | None:
    """Read the shipping-deadline extension of a conversation's sale

     Where the extension of the shipping deadline of the sale in one of the seller's conversations
    stands, as the conversation's « Prolonger le délai d'envoi » button of the app reads it. A
    conversation with several sales to ship is about the oldest one that can still be asked for. On
    Vinted, a sale still to ship can receive ONE request for more time to ship, ever: Vinted asks the
    buyer to accept up to 5 more business days (the longest option it offers), and a buyer who refuses
    leaves the deadline unchanged. The state comes from ControlResell's data only (Vinted is not read):
    `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days ago, never asked for: `orderId`
    can be asked now), `IN_PROGRESS` (sent, Vinted has not answered yet), `REQUESTED` (the buyer still
    has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for this sale: nothing was sent),
    `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14 days, an account not connected or
    not on Vinted, or a request that kept failing). Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ShippingExtension
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
