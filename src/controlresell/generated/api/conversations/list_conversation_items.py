from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.conversation_item_page import ConversationItemPage
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/conversations/{id}/items".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConversationItemPage | ErrorResponse:
    if response.status_code == 200:
        response_200 = ConversationItemPage.from_dict(response.json())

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
) -> Response[ConversationItemPage | ErrorResponse]:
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
) -> Response[ConversationItemPage | ErrorResponse]:
    """List the items of a conversation

     The seller's items a conversation is about, in one page (`nextCursor` is `null`), by identifier: a
    bundle the buyer made gives all its items. An item comes from a sale of the conversation, an offer
    or a bundle of it on the marketplace, or was removed from it (`link`). Each is a summary: the whole
    item is `GET /items/{id}`, its price is the listing's price now. The items of an offer's transaction
    (`transactionId`) are those whose `transactionIds` contain it, as known now; the offer's
    `originalPrice` is the total recorded with it. Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConversationItemPage | ErrorResponse]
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
) -> ConversationItemPage | ErrorResponse | None:
    """List the items of a conversation

     The seller's items a conversation is about, in one page (`nextCursor` is `null`), by identifier: a
    bundle the buyer made gives all its items. An item comes from a sale of the conversation, an offer
    or a bundle of it on the marketplace, or was removed from it (`link`). Each is a summary: the whole
    item is `GET /items/{id}`, its price is the listing's price now. The items of an offer's transaction
    (`transactionId`) are those whose `transactionIds` contain it, as known now; the offer's
    `originalPrice` is the total recorded with it. Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConversationItemPage | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ConversationItemPage | ErrorResponse]:
    """List the items of a conversation

     The seller's items a conversation is about, in one page (`nextCursor` is `null`), by identifier: a
    bundle the buyer made gives all its items. An item comes from a sale of the conversation, an offer
    or a bundle of it on the marketplace, or was removed from it (`link`). Each is a summary: the whole
    item is `GET /items/{id}`, its price is the listing's price now. The items of an offer's transaction
    (`transactionId`) are those whose `transactionIds` contain it, as known now; the offer's
    `originalPrice` is the total recorded with it. Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConversationItemPage | ErrorResponse]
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
) -> ConversationItemPage | ErrorResponse | None:
    """List the items of a conversation

     The seller's items a conversation is about, in one page (`nextCursor` is `null`), by identifier: a
    bundle the buyer made gives all its items. An item comes from a sale of the conversation, an offer
    or a bundle of it on the marketplace, or was removed from it (`link`). Each is a summary: the whole
    item is `GET /items/{id}`, its price is the listing's price now. The items of an offer's transaction
    (`transactionId`) are those whose `transactionIds` contain it, as known now; the offer's
    `originalPrice` is the total recorded with it. Requires `conversations:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConversationItemPage | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
