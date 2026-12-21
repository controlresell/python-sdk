from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.item_price_estimation import ItemPriceEstimation
from ...types import Response


def _get_kwargs(
    id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/items/{id}/price-estimation".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ItemPriceEstimation:
    if response.status_code == 200:
        response_200 = ItemPriceEstimation.from_dict(response.json())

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
) -> Response[ErrorResponse | ItemPriceEstimation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ItemPriceEstimation]:
    """The suggested price of an item

     The figures the app shows under the listing price when the seller creates or edits the item: the
    suggested listing price, what the seller will probably get after negotiation (to show after the
    listing price, never alone), the chance of selling within 30 days and the delay at that price and at
    other prices, and the prices of comparable sales. These are predictions, not promises. `estimation`
    is `null` when there is nothing to suggest for this item right now: not an error, the seller keeps
    their own price. Reading it changes nothing on the item. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemPriceEstimation]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | ItemPriceEstimation | None:
    """The suggested price of an item

     The figures the app shows under the listing price when the seller creates or edits the item: the
    suggested listing price, what the seller will probably get after negotiation (to show after the
    listing price, never alone), the chance of selling within 30 days and the delay at that price and at
    other prices, and the prices of comparable sales. These are predictions, not promises. `estimation`
    is `null` when there is nothing to suggest for this item right now: not an error, the seller keeps
    their own price. Reading it changes nothing on the item. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemPriceEstimation
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ItemPriceEstimation]:
    """The suggested price of an item

     The figures the app shows under the listing price when the seller creates or edits the item: the
    suggested listing price, what the seller will probably get after negotiation (to show after the
    listing price, never alone), the chance of selling within 30 days and the delay at that price and at
    other prices, and the prices of comparable sales. These are predictions, not promises. `estimation`
    is `null` when there is nothing to suggest for this item right now: not an error, the seller keeps
    their own price. Reading it changes nothing on the item. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemPriceEstimation]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | ItemPriceEstimation | None:
    """The suggested price of an item

     The figures the app shows under the listing price when the seller creates or edits the item: the
    suggested listing price, what the seller will probably get after negotiation (to show after the
    listing price, never alone), the chance of selling within 30 days and the delay at that price and at
    other prices, and the prices of comparable sales. These are predictions, not promises. `estimation`
    is `null` when there is nothing to suggest for this item right now: not an error, the seller keeps
    their own price. Reading it changes nothing on the item. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemPriceEstimation
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
