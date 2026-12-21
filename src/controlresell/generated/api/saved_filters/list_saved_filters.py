from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.saved_filter_page import SavedFilterPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/saved-filters",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SavedFilterPage:
    if response.status_code == 200:
        response_200 = SavedFilterPage.from_dict(response.json())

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
) -> Response[ErrorResponse | SavedFilterPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | SavedFilterPage]:
    """List the seller's saved filters

     The seller's saved filters, each with its identifier and criteria, by identifier, one page at a
    time: it says what the `savedFiltersId` of a case targets. A case of a preference (negotiation,
    favorite messages, AI messages) applies to some items only through the saved filter its
    `savedFiltersId` names; a case without one is the default case. A filter's `criteria` are the ones a
    case is chosen on: accounts, marketplaces, transaction type, categories, brands, sizes, labels,
    asking price, favorite and view counts, purchase and sale dates, times of day. A criterion no case
    reads (a search of the Stock screen...) is not shown. Price bounds are in the seller's currency.
    Requires `items:read`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SavedFilterPage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | SavedFilterPage | None:
    """List the seller's saved filters

     The seller's saved filters, each with its identifier and criteria, by identifier, one page at a
    time: it says what the `savedFiltersId` of a case targets. A case of a preference (negotiation,
    favorite messages, AI messages) applies to some items only through the saved filter its
    `savedFiltersId` names; a case without one is the default case. A filter's `criteria` are the ones a
    case is chosen on: accounts, marketplaces, transaction type, categories, brands, sizes, labels,
    asking price, favorite and view counts, purchase and sale dates, times of day. A criterion no case
    reads (a search of the Stock screen...) is not shown. Price bounds are in the seller's currency.
    Requires `items:read`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SavedFilterPage
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | SavedFilterPage]:
    """List the seller's saved filters

     The seller's saved filters, each with its identifier and criteria, by identifier, one page at a
    time: it says what the `savedFiltersId` of a case targets. A case of a preference (negotiation,
    favorite messages, AI messages) applies to some items only through the saved filter its
    `savedFiltersId` names; a case without one is the default case. A filter's `criteria` are the ones a
    case is chosen on: accounts, marketplaces, transaction type, categories, brands, sizes, labels,
    asking price, favorite and view counts, purchase and sale dates, times of day. A criterion no case
    reads (a search of the Stock screen...) is not shown. Price bounds are in the seller's currency.
    Requires `items:read`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SavedFilterPage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | SavedFilterPage | None:
    """List the seller's saved filters

     The seller's saved filters, each with its identifier and criteria, by identifier, one page at a
    time: it says what the `savedFiltersId` of a case targets. A case of a preference (negotiation,
    favorite messages, AI messages) applies to some items only through the saved filter its
    `savedFiltersId` names; a case without one is the default case. A filter's `criteria` are the ones a
    case is chosen on: accounts, marketplaces, transaction type, categories, brands, sizes, labels,
    asking price, favorite and view counts, purchase and sale dates, times of day. A criterion no case
    reads (a search of the Stock screen...) is not shown. Price bounds are in the seller's currency.
    Requires `items:read`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SavedFilterPage
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
