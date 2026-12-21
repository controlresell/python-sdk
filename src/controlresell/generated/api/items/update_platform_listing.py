from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.platform_listing import PlatformListing
from ...models.platform_listing_update_request import PlatformListingUpdateRequest
from ...types import Response


def _get_kwargs(
    id: int,
    platform: str,
    *,
    body: PlatformListingUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/public/v1/items/{id}/platform-listings/{platform}".format(
            id=quote(str(id), safe=""),
            platform=quote(str(platform), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PlatformListing:
    if response.status_code == 200:
        response_200 = PlatformListing.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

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
) -> Response[ErrorResponse | PlatformListing]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    platform: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlatformListingUpdateRequest,
) -> Response[ErrorResponse | PlatformListing]:
    """Set the price of an item on one marketplace

     Sets what the item's tab on one marketplace replaces of the item, its `price` today, as the app does
    when the seller types a price in the tab of a marketplace (« Modifié pour <plateforme> »): a price
    different from the item's own `estimatedPrice`, on Vinted, Leboncoin or any other marketplace
    (`platform` is one of EBAY, ETSY, SHOPIFY, SUMUP, VINTED, VESTIAIRE, LEBONCOIN). It is a JSON merge
    patch: a field left out keeps its value, `price: null` takes the price back to the item's own, `{}`
    changes nothing. The price is in the item's currency (`{amount, currency}`, EUR when it has none;
    another currency is a `422 currency_mismatch`), from 0.01 to 30,000. It is written on every account
    the seller has on the marketplace: an account where the item is not online publishes at it, the next
    time the item is published or republished, and an account where the item is online gets its listing
    edited to it at once, when the marketplace allows it (read the result on `GET
    /items/{id}/listings`). A republication with `targetPrice` is another way to set the price of an
    online listing. An item imported as a purchase is refused (`400 items_purchase_not_sellable`).
    Requires `items:write`.

    Args:
        id (int):
        platform (str):
        body (PlatformListingUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PlatformListing]
    """

    kwargs = _get_kwargs(
        id=id,
        platform=platform,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    platform: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlatformListingUpdateRequest,
) -> ErrorResponse | PlatformListing | None:
    """Set the price of an item on one marketplace

     Sets what the item's tab on one marketplace replaces of the item, its `price` today, as the app does
    when the seller types a price in the tab of a marketplace (« Modifié pour <plateforme> »): a price
    different from the item's own `estimatedPrice`, on Vinted, Leboncoin or any other marketplace
    (`platform` is one of EBAY, ETSY, SHOPIFY, SUMUP, VINTED, VESTIAIRE, LEBONCOIN). It is a JSON merge
    patch: a field left out keeps its value, `price: null` takes the price back to the item's own, `{}`
    changes nothing. The price is in the item's currency (`{amount, currency}`, EUR when it has none;
    another currency is a `422 currency_mismatch`), from 0.01 to 30,000. It is written on every account
    the seller has on the marketplace: an account where the item is not online publishes at it, the next
    time the item is published or republished, and an account where the item is online gets its listing
    edited to it at once, when the marketplace allows it (read the result on `GET
    /items/{id}/listings`). A republication with `targetPrice` is another way to set the price of an
    online listing. An item imported as a purchase is refused (`400 items_purchase_not_sellable`).
    Requires `items:write`.

    Args:
        id (int):
        platform (str):
        body (PlatformListingUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PlatformListing
    """

    return sync_detailed(
        id=id,
        platform=platform,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: int,
    platform: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlatformListingUpdateRequest,
) -> Response[ErrorResponse | PlatformListing]:
    """Set the price of an item on one marketplace

     Sets what the item's tab on one marketplace replaces of the item, its `price` today, as the app does
    when the seller types a price in the tab of a marketplace (« Modifié pour <plateforme> »): a price
    different from the item's own `estimatedPrice`, on Vinted, Leboncoin or any other marketplace
    (`platform` is one of EBAY, ETSY, SHOPIFY, SUMUP, VINTED, VESTIAIRE, LEBONCOIN). It is a JSON merge
    patch: a field left out keeps its value, `price: null` takes the price back to the item's own, `{}`
    changes nothing. The price is in the item's currency (`{amount, currency}`, EUR when it has none;
    another currency is a `422 currency_mismatch`), from 0.01 to 30,000. It is written on every account
    the seller has on the marketplace: an account where the item is not online publishes at it, the next
    time the item is published or republished, and an account where the item is online gets its listing
    edited to it at once, when the marketplace allows it (read the result on `GET
    /items/{id}/listings`). A republication with `targetPrice` is another way to set the price of an
    online listing. An item imported as a purchase is refused (`400 items_purchase_not_sellable`).
    Requires `items:write`.

    Args:
        id (int):
        platform (str):
        body (PlatformListingUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PlatformListing]
    """

    kwargs = _get_kwargs(
        id=id,
        platform=platform,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    platform: str,
    *,
    client: AuthenticatedClient | Client,
    body: PlatformListingUpdateRequest,
) -> ErrorResponse | PlatformListing | None:
    """Set the price of an item on one marketplace

     Sets what the item's tab on one marketplace replaces of the item, its `price` today, as the app does
    when the seller types a price in the tab of a marketplace (« Modifié pour <plateforme> »): a price
    different from the item's own `estimatedPrice`, on Vinted, Leboncoin or any other marketplace
    (`platform` is one of EBAY, ETSY, SHOPIFY, SUMUP, VINTED, VESTIAIRE, LEBONCOIN). It is a JSON merge
    patch: a field left out keeps its value, `price: null` takes the price back to the item's own, `{}`
    changes nothing. The price is in the item's currency (`{amount, currency}`, EUR when it has none;
    another currency is a `422 currency_mismatch`), from 0.01 to 30,000. It is written on every account
    the seller has on the marketplace: an account where the item is not online publishes at it, the next
    time the item is published or republished, and an account where the item is online gets its listing
    edited to it at once, when the marketplace allows it (read the result on `GET
    /items/{id}/listings`). A republication with `targetPrice` is another way to set the price of an
    online listing. An item imported as a purchase is refused (`400 items_purchase_not_sellable`).
    Requires `items:write`.

    Args:
        id (int):
        platform (str):
        body (PlatformListingUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PlatformListing
    """

    return (
        await asyncio_detailed(
            id=id,
            platform=platform,
            client=client,
            body=body,
        )
    ).parsed
