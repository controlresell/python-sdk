from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.saved_filter import SavedFilter
from ...models.saved_filter_update_request import SavedFilterUpdateRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: SavedFilterUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/public/v1/saved-filters/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SavedFilter:
    if response.status_code == 200:
        response_200 = SavedFilter.from_dict(response.json())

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
) -> Response[ErrorResponse | SavedFilter]:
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
    body: SavedFilterUpdateRequest,
) -> Response[ErrorResponse | SavedFilter]:
    """Change the criteria of a saved filter

     Replaces the case criteria of one of the seller's saved filters, as the app saves a view of the
    Stock screen: send every criterion to keep, as `GET /saved-filters` gives them, with what changes (a
    criterion left out or `null` is removed). The criteria a case does not read (the Stock screen's
    search, statuses, sort...), which this API does not show, are kept as they are. A case that points
    at the filter then applies to the new criteria. A case of a preference (negotiation, favorite
    messages, AI messages) applies to some items only through the saved filter its `savedFiltersId`
    names; a case without one is the default case. A filter's `criteria` are the ones a case is chosen
    on: accounts, marketplaces, transaction type, categories, brands, sizes, labels, asking price,
    favorite and view counts, purchase and sale dates, times of day. Only these criteria are accepted
    (`accountIds`, `platforms`, `transactionType`, `categoryIds`, `brandIds`, `sizeIds`, `labelIds`,
    `estimatedPrice`, `favoritesCount`, `viewsCount`, `purchaseDate`, `sellingDate`, `timeRanges`): any
    other field is a `400 bad_request`, and no criterion at all a `422 empty_saved_filter` (delete the
    filter instead). `accountIds` are accounts of the seller (another one is a `404 account_not_found`);
    price bounds are in the seller's currency (another one is `422 currency_mismatch`); times of day are
    `HH:mm`, Europe/Paris. Another seller's filter is a `404 saved_filter_not_found`. Nothing is changed
    on a refusal. Requires `items:write`.

    Args:
        id (UUID):
        body (SavedFilterUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SavedFilter]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SavedFilterUpdateRequest,
) -> ErrorResponse | SavedFilter | None:
    """Change the criteria of a saved filter

     Replaces the case criteria of one of the seller's saved filters, as the app saves a view of the
    Stock screen: send every criterion to keep, as `GET /saved-filters` gives them, with what changes (a
    criterion left out or `null` is removed). The criteria a case does not read (the Stock screen's
    search, statuses, sort...), which this API does not show, are kept as they are. A case that points
    at the filter then applies to the new criteria. A case of a preference (negotiation, favorite
    messages, AI messages) applies to some items only through the saved filter its `savedFiltersId`
    names; a case without one is the default case. A filter's `criteria` are the ones a case is chosen
    on: accounts, marketplaces, transaction type, categories, brands, sizes, labels, asking price,
    favorite and view counts, purchase and sale dates, times of day. Only these criteria are accepted
    (`accountIds`, `platforms`, `transactionType`, `categoryIds`, `brandIds`, `sizeIds`, `labelIds`,
    `estimatedPrice`, `favoritesCount`, `viewsCount`, `purchaseDate`, `sellingDate`, `timeRanges`): any
    other field is a `400 bad_request`, and no criterion at all a `422 empty_saved_filter` (delete the
    filter instead). `accountIds` are accounts of the seller (another one is a `404 account_not_found`);
    price bounds are in the seller's currency (another one is `422 currency_mismatch`); times of day are
    `HH:mm`, Europe/Paris. Another seller's filter is a `404 saved_filter_not_found`. Nothing is changed
    on a refusal. Requires `items:write`.

    Args:
        id (UUID):
        body (SavedFilterUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SavedFilter
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SavedFilterUpdateRequest,
) -> Response[ErrorResponse | SavedFilter]:
    """Change the criteria of a saved filter

     Replaces the case criteria of one of the seller's saved filters, as the app saves a view of the
    Stock screen: send every criterion to keep, as `GET /saved-filters` gives them, with what changes (a
    criterion left out or `null` is removed). The criteria a case does not read (the Stock screen's
    search, statuses, sort...), which this API does not show, are kept as they are. A case that points
    at the filter then applies to the new criteria. A case of a preference (negotiation, favorite
    messages, AI messages) applies to some items only through the saved filter its `savedFiltersId`
    names; a case without one is the default case. A filter's `criteria` are the ones a case is chosen
    on: accounts, marketplaces, transaction type, categories, brands, sizes, labels, asking price,
    favorite and view counts, purchase and sale dates, times of day. Only these criteria are accepted
    (`accountIds`, `platforms`, `transactionType`, `categoryIds`, `brandIds`, `sizeIds`, `labelIds`,
    `estimatedPrice`, `favoritesCount`, `viewsCount`, `purchaseDate`, `sellingDate`, `timeRanges`): any
    other field is a `400 bad_request`, and no criterion at all a `422 empty_saved_filter` (delete the
    filter instead). `accountIds` are accounts of the seller (another one is a `404 account_not_found`);
    price bounds are in the seller's currency (another one is `422 currency_mismatch`); times of day are
    `HH:mm`, Europe/Paris. Another seller's filter is a `404 saved_filter_not_found`. Nothing is changed
    on a refusal. Requires `items:write`.

    Args:
        id (UUID):
        body (SavedFilterUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SavedFilter]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SavedFilterUpdateRequest,
) -> ErrorResponse | SavedFilter | None:
    """Change the criteria of a saved filter

     Replaces the case criteria of one of the seller's saved filters, as the app saves a view of the
    Stock screen: send every criterion to keep, as `GET /saved-filters` gives them, with what changes (a
    criterion left out or `null` is removed). The criteria a case does not read (the Stock screen's
    search, statuses, sort...), which this API does not show, are kept as they are. A case that points
    at the filter then applies to the new criteria. A case of a preference (negotiation, favorite
    messages, AI messages) applies to some items only through the saved filter its `savedFiltersId`
    names; a case without one is the default case. A filter's `criteria` are the ones a case is chosen
    on: accounts, marketplaces, transaction type, categories, brands, sizes, labels, asking price,
    favorite and view counts, purchase and sale dates, times of day. Only these criteria are accepted
    (`accountIds`, `platforms`, `transactionType`, `categoryIds`, `brandIds`, `sizeIds`, `labelIds`,
    `estimatedPrice`, `favoritesCount`, `viewsCount`, `purchaseDate`, `sellingDate`, `timeRanges`): any
    other field is a `400 bad_request`, and no criterion at all a `422 empty_saved_filter` (delete the
    filter instead). `accountIds` are accounts of the seller (another one is a `404 account_not_found`);
    price bounds are in the seller's currency (another one is `422 currency_mismatch`); times of day are
    `HH:mm`, Europe/Paris. Another seller's filter is a `404 saved_filter_not_found`. Nothing is changed
    on a refusal. Requires `items:write`.

    Args:
        id (UUID):
        body (SavedFilterUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SavedFilter
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
