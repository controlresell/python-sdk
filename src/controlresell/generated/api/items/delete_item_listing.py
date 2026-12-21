from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.scheduled_action import ScheduledAction
from ...types import Response


def _get_kwargs(
    id: int,
    listing_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/public/v1/items/{id}/listings/{listing_id}".format(
            id=quote(str(id), safe=""),
            listing_id=quote(str(listing_id), safe=""),
        ),
    }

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
    listing_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ScheduledAction]:
    """Delete one listing of an item from its marketplace

     Takes one listing of an item of the seller's stock off its marketplace, the item kept in
    ControlResell, exactly as the app's "Delete from platforms only" and the MCP tool
    `delete_item_listing` do. The listing is an id of `GET /items/{id}/listings`, the one `item.sold`
    names as `listingId` for the listing sold. Only an `ONLINE` listing is deleted (`409
    listing_not_online` otherwise, with its `status`); an account that cannot act now (disconnected,
    locked, paused, without subscription) is refused (`422 listing_delete_refused`, `params.temporary`
    is `true` when it lifts alone). Once the delete is sent, the item's scheduled publication,
    republication and update on that account are cancelled. The delete runs on the account's browser:
    read its result on `GET /items/{id}/listings` (status `DELETED`). While it runs, a new call is `409
    listing_delete_in_progress`; once done, `409 listing_not_online` with `status` `DELETED`. No
    `Idempotency-Key` is needed. Requires `items:write`; costs 5 units of the rate limit.

    Args:
        id (int):
        listing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ScheduledAction]
    """

    kwargs = _get_kwargs(
        id=id,
        listing_id=listing_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    listing_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | ScheduledAction | None:
    """Delete one listing of an item from its marketplace

     Takes one listing of an item of the seller's stock off its marketplace, the item kept in
    ControlResell, exactly as the app's "Delete from platforms only" and the MCP tool
    `delete_item_listing` do. The listing is an id of `GET /items/{id}/listings`, the one `item.sold`
    names as `listingId` for the listing sold. Only an `ONLINE` listing is deleted (`409
    listing_not_online` otherwise, with its `status`); an account that cannot act now (disconnected,
    locked, paused, without subscription) is refused (`422 listing_delete_refused`, `params.temporary`
    is `true` when it lifts alone). Once the delete is sent, the item's scheduled publication,
    republication and update on that account are cancelled. The delete runs on the account's browser:
    read its result on `GET /items/{id}/listings` (status `DELETED`). While it runs, a new call is `409
    listing_delete_in_progress`; once done, `409 listing_not_online` with `status` `DELETED`. No
    `Idempotency-Key` is needed. Requires `items:write`; costs 5 units of the rate limit.

    Args:
        id (int):
        listing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ScheduledAction
    """

    return sync_detailed(
        id=id,
        listing_id=listing_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: int,
    listing_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ScheduledAction]:
    """Delete one listing of an item from its marketplace

     Takes one listing of an item of the seller's stock off its marketplace, the item kept in
    ControlResell, exactly as the app's "Delete from platforms only" and the MCP tool
    `delete_item_listing` do. The listing is an id of `GET /items/{id}/listings`, the one `item.sold`
    names as `listingId` for the listing sold. Only an `ONLINE` listing is deleted (`409
    listing_not_online` otherwise, with its `status`); an account that cannot act now (disconnected,
    locked, paused, without subscription) is refused (`422 listing_delete_refused`, `params.temporary`
    is `true` when it lifts alone). Once the delete is sent, the item's scheduled publication,
    republication and update on that account are cancelled. The delete runs on the account's browser:
    read its result on `GET /items/{id}/listings` (status `DELETED`). While it runs, a new call is `409
    listing_delete_in_progress`; once done, `409 listing_not_online` with `status` `DELETED`. No
    `Idempotency-Key` is needed. Requires `items:write`; costs 5 units of the rate limit.

    Args:
        id (int):
        listing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ScheduledAction]
    """

    kwargs = _get_kwargs(
        id=id,
        listing_id=listing_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    listing_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | ScheduledAction | None:
    """Delete one listing of an item from its marketplace

     Takes one listing of an item of the seller's stock off its marketplace, the item kept in
    ControlResell, exactly as the app's "Delete from platforms only" and the MCP tool
    `delete_item_listing` do. The listing is an id of `GET /items/{id}/listings`, the one `item.sold`
    names as `listingId` for the listing sold. Only an `ONLINE` listing is deleted (`409
    listing_not_online` otherwise, with its `status`); an account that cannot act now (disconnected,
    locked, paused, without subscription) is refused (`422 listing_delete_refused`, `params.temporary`
    is `true` when it lifts alone). Once the delete is sent, the item's scheduled publication,
    republication and update on that account are cancelled. The delete runs on the account's browser:
    read its result on `GET /items/{id}/listings` (status `DELETED`). While it runs, a new call is `409
    listing_delete_in_progress`; once done, `409 listing_not_online` with `status` `DELETED`. No
    `Idempotency-Key` is needed. Requires `items:write`; costs 5 units of the rate limit.

    Args:
        id (int):
        listing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ScheduledAction
    """

    return (
        await asyncio_detailed(
            id=id,
            listing_id=listing_id,
            client=client,
        )
    ).parsed
