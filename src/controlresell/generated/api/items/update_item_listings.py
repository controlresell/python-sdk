from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.scheduled_action import ScheduledAction
from ...models.update_listings_request import UpdateListingsRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    body: UpdateListingsRequest | Unset = UNSET,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/items/{id}/update-listings".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ScheduledAction:
    if response.status_code == 202:
        response_202 = ScheduledAction.from_dict(response.json())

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
) -> Response[ErrorResponse | ScheduledAction]:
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
    body: UpdateListingsRequest | Unset = UNSET,
    idempotency_key: str,
) -> Response[ErrorResponse | ScheduledAction]:
    """Send an item to its listings online

     Schedules the update of the item's listings online with the item as ControlResell holds it, now or
    at `scheduledAt` (at most 30 days ahead), as the update the app schedules when the seller saves the
    item: the listings are edited, not republished. Vinted gets the whole listing (photos only when they
    changed since it went online); eBay gets the title, the description and the price; Leboncoin the
    title and the description with `includeText` only, the price with `includePrice` only. Changing an
    item (`PATCH /items/{id}`) already sends it to its listings online about a minute later; call this
    route to send it again (an update that failed, a listing edited on the marketplace, a change made by
    an AI analysis). A change that reaches the listing before `scheduledAt` sends the item a minute
    after it instead, with these options, and the receipt's update is replaced. `includeText` sends the
    item's text even over a text a republication rewrote on Vinted; `includePrice` sends the seller's
    price, otherwise the listing keeps its price online. Without `accountIds`, every account the item is
    online on. Refused per account (`update_listings_refused`, `params.refusedAccountIds` and
    `params.scheduledAccountIds`): no listing online there (`item_not_online`), Vestiaire Collective,
    Etsy, Shopify and SumUp, which ControlResell does not edit (`update_not_supported`), Leboncoin
    without `includeText` nor `includePrice` (`nothing_to_update`), an action already scheduled or an
    account that cannot act now. Online nowhere: `item_not_listed`. The update runs on the account's
    browser: read its result on `GET /items/{id}/listings` and `GET /items/{id}/history`. Requires
    `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (UpdateListingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ScheduledAction]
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
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingsRequest | Unset = UNSET,
    idempotency_key: str,
) -> ErrorResponse | ScheduledAction | None:
    """Send an item to its listings online

     Schedules the update of the item's listings online with the item as ControlResell holds it, now or
    at `scheduledAt` (at most 30 days ahead), as the update the app schedules when the seller saves the
    item: the listings are edited, not republished. Vinted gets the whole listing (photos only when they
    changed since it went online); eBay gets the title, the description and the price; Leboncoin the
    title and the description with `includeText` only, the price with `includePrice` only. Changing an
    item (`PATCH /items/{id}`) already sends it to its listings online about a minute later; call this
    route to send it again (an update that failed, a listing edited on the marketplace, a change made by
    an AI analysis). A change that reaches the listing before `scheduledAt` sends the item a minute
    after it instead, with these options, and the receipt's update is replaced. `includeText` sends the
    item's text even over a text a republication rewrote on Vinted; `includePrice` sends the seller's
    price, otherwise the listing keeps its price online. Without `accountIds`, every account the item is
    online on. Refused per account (`update_listings_refused`, `params.refusedAccountIds` and
    `params.scheduledAccountIds`): no listing online there (`item_not_online`), Vestiaire Collective,
    Etsy, Shopify and SumUp, which ControlResell does not edit (`update_not_supported`), Leboncoin
    without `includeText` nor `includePrice` (`nothing_to_update`), an action already scheduled or an
    account that cannot act now. Online nowhere: `item_not_listed`. The update runs on the account's
    browser: read its result on `GET /items/{id}/listings` and `GET /items/{id}/history`. Requires
    `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (UpdateListingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ScheduledAction
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingsRequest | Unset = UNSET,
    idempotency_key: str,
) -> Response[ErrorResponse | ScheduledAction]:
    """Send an item to its listings online

     Schedules the update of the item's listings online with the item as ControlResell holds it, now or
    at `scheduledAt` (at most 30 days ahead), as the update the app schedules when the seller saves the
    item: the listings are edited, not republished. Vinted gets the whole listing (photos only when they
    changed since it went online); eBay gets the title, the description and the price; Leboncoin the
    title and the description with `includeText` only, the price with `includePrice` only. Changing an
    item (`PATCH /items/{id}`) already sends it to its listings online about a minute later; call this
    route to send it again (an update that failed, a listing edited on the marketplace, a change made by
    an AI analysis). A change that reaches the listing before `scheduledAt` sends the item a minute
    after it instead, with these options, and the receipt's update is replaced. `includeText` sends the
    item's text even over a text a republication rewrote on Vinted; `includePrice` sends the seller's
    price, otherwise the listing keeps its price online. Without `accountIds`, every account the item is
    online on. Refused per account (`update_listings_refused`, `params.refusedAccountIds` and
    `params.scheduledAccountIds`): no listing online there (`item_not_online`), Vestiaire Collective,
    Etsy, Shopify and SumUp, which ControlResell does not edit (`update_not_supported`), Leboncoin
    without `includeText` nor `includePrice` (`nothing_to_update`), an action already scheduled or an
    account that cannot act now. Online nowhere: `item_not_listed`. The update runs on the account's
    browser: read its result on `GET /items/{id}/listings` and `GET /items/{id}/history`. Requires
    `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (UpdateListingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ScheduledAction]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateListingsRequest | Unset = UNSET,
    idempotency_key: str,
) -> ErrorResponse | ScheduledAction | None:
    """Send an item to its listings online

     Schedules the update of the item's listings online with the item as ControlResell holds it, now or
    at `scheduledAt` (at most 30 days ahead), as the update the app schedules when the seller saves the
    item: the listings are edited, not republished. Vinted gets the whole listing (photos only when they
    changed since it went online); eBay gets the title, the description and the price; Leboncoin the
    title and the description with `includeText` only, the price with `includePrice` only. Changing an
    item (`PATCH /items/{id}`) already sends it to its listings online about a minute later; call this
    route to send it again (an update that failed, a listing edited on the marketplace, a change made by
    an AI analysis). A change that reaches the listing before `scheduledAt` sends the item a minute
    after it instead, with these options, and the receipt's update is replaced. `includeText` sends the
    item's text even over a text a republication rewrote on Vinted; `includePrice` sends the seller's
    price, otherwise the listing keeps its price online. Without `accountIds`, every account the item is
    online on. Refused per account (`update_listings_refused`, `params.refusedAccountIds` and
    `params.scheduledAccountIds`): no listing online there (`item_not_online`), Vestiaire Collective,
    Etsy, Shopify and SumUp, which ControlResell does not edit (`update_not_supported`), Leboncoin
    without `includeText` nor `includePrice` (`nothing_to_update`), an action already scheduled or an
    account that cannot act now. Online nowhere: `item_not_listed`. The update runs on the account's
    browser: read its result on `GET /items/{id}/listings` and `GET /items/{id}/history`. Requires
    `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (UpdateListingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ScheduledAction
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
