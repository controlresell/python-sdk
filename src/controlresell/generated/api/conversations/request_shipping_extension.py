from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.shipping_extension import ShippingExtension
from ...models.shipping_extension_request import ShippingExtensionRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ShippingExtensionRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/conversations/{id}/shipping-extension".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ShippingExtension:
    if response.status_code == 202:
        response_202 = ShippingExtension.from_dict(response.json())

        return response_202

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
    body: ShippingExtensionRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | ShippingExtension]:
    """Ask Vinted for more time to ship a sale

     Asks Vinted now for more time to ship the sale `orderId` of one of the seller's conversations, like
    the conversation's « Prolonger le délai d'envoi » button of the app once confirmed: the sale's only
    request, which cannot be taken back; a message also goes to the buyer when the seller's automatic
    answers are on. Only the sale `GET` gives as `AVAILABLE` is asked for: another one, or nothing to
    ask for, is a 409 `shipping_extension_unavailable`, nothing sent, with where the named sale stands
    in `error.params` (`state`, `orderId`) and `saleToAsk` when the conversation's sale to ask for is
    now another one, which the seller has to confirm. The answer is `IN_PROGRESS`: read `GET` again
    later for Vinted's answer. On Vinted, a sale still to ship can receive ONE request for more time to
    ship, ever: Vinted asks the buyer to accept up to 5 more business days (the longest option it
    offers), and a buyer who refuses leaves the deadline unchanged. The state comes from ControlResell's
    data only (Vinted is not read): `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days
    ago, never asked for: `orderId` can be asked now), `IN_PROGRESS` (sent, Vinted has not answered
    yet), `REQUESTED` (the buyer still has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for
    this sale: nothing was sent), `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14
    days, an account not connected or not on Vinted, or a request that kept failing). Requires
    `conversations:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):
        body (ShippingExtensionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ShippingExtension]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShippingExtensionRequest,
    idempotency_key: str,
) -> ErrorResponse | ShippingExtension | None:
    """Ask Vinted for more time to ship a sale

     Asks Vinted now for more time to ship the sale `orderId` of one of the seller's conversations, like
    the conversation's « Prolonger le délai d'envoi » button of the app once confirmed: the sale's only
    request, which cannot be taken back; a message also goes to the buyer when the seller's automatic
    answers are on. Only the sale `GET` gives as `AVAILABLE` is asked for: another one, or nothing to
    ask for, is a 409 `shipping_extension_unavailable`, nothing sent, with where the named sale stands
    in `error.params` (`state`, `orderId`) and `saleToAsk` when the conversation's sale to ask for is
    now another one, which the seller has to confirm. The answer is `IN_PROGRESS`: read `GET` again
    later for Vinted's answer. On Vinted, a sale still to ship can receive ONE request for more time to
    ship, ever: Vinted asks the buyer to accept up to 5 more business days (the longest option it
    offers), and a buyer who refuses leaves the deadline unchanged. The state comes from ControlResell's
    data only (Vinted is not read): `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days
    ago, never asked for: `orderId` can be asked now), `IN_PROGRESS` (sent, Vinted has not answered
    yet), `REQUESTED` (the buyer still has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for
    this sale: nothing was sent), `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14
    days, an account not connected or not on Vinted, or a request that kept failing). Requires
    `conversations:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):
        body (ShippingExtensionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ShippingExtension
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShippingExtensionRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | ShippingExtension]:
    """Ask Vinted for more time to ship a sale

     Asks Vinted now for more time to ship the sale `orderId` of one of the seller's conversations, like
    the conversation's « Prolonger le délai d'envoi » button of the app once confirmed: the sale's only
    request, which cannot be taken back; a message also goes to the buyer when the seller's automatic
    answers are on. Only the sale `GET` gives as `AVAILABLE` is asked for: another one, or nothing to
    ask for, is a 409 `shipping_extension_unavailable`, nothing sent, with where the named sale stands
    in `error.params` (`state`, `orderId`) and `saleToAsk` when the conversation's sale to ask for is
    now another one, which the seller has to confirm. The answer is `IN_PROGRESS`: read `GET` again
    later for Vinted's answer. On Vinted, a sale still to ship can receive ONE request for more time to
    ship, ever: Vinted asks the buyer to accept up to 5 more business days (the longest option it
    offers), and a buyer who refuses leaves the deadline unchanged. The state comes from ControlResell's
    data only (Vinted is not read): `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days
    ago, never asked for: `orderId` can be asked now), `IN_PROGRESS` (sent, Vinted has not answered
    yet), `REQUESTED` (the buyer still has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for
    this sale: nothing was sent), `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14
    days, an account not connected or not on Vinted, or a request that kept failing). Requires
    `conversations:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):
        body (ShippingExtensionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ShippingExtension]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShippingExtensionRequest,
    idempotency_key: str,
) -> ErrorResponse | ShippingExtension | None:
    """Ask Vinted for more time to ship a sale

     Asks Vinted now for more time to ship the sale `orderId` of one of the seller's conversations, like
    the conversation's « Prolonger le délai d'envoi » button of the app once confirmed: the sale's only
    request, which cannot be taken back; a message also goes to the buyer when the seller's automatic
    answers are on. Only the sale `GET` gives as `AVAILABLE` is asked for: another one, or nothing to
    ask for, is a 409 `shipping_extension_unavailable`, nothing sent, with where the named sale stands
    in `error.params` (`state`, `orderId`) and `saleToAsk` when the conversation's sale to ask for is
    now another one, which the seller has to confirm. The answer is `IN_PROGRESS`: read `GET` again
    later for Vinted's answer. On Vinted, a sale still to ship can receive ONE request for more time to
    ship, ever: Vinted asks the buyer to accept up to 5 more business days (the longest option it
    offers), and a buyer who refuses leaves the deadline unchanged. The state comes from ControlResell's
    data only (Vinted is not read): `AVAILABLE` (a Vinted sale still to ship, placed less than 14 days
    ago, never asked for: `orderId` can be asked now), `IN_PROGRESS` (sent, Vinted has not answered
    yet), `REQUESTED` (the buyer still has to accept it), `NOT_ALLOWED` (Vinted no longer offers it for
    this sale: nothing was sent), `UNAVAILABLE` (nothing to ask for: no sale to ship of less than 14
    days, an account not connected or not on Vinted, or a request that kept failing). Requires
    `conversations:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):
        body (ShippingExtensionRequest):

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
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
