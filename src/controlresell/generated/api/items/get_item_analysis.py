from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.item_analysis import ItemAnalysis
from ...types import Response


def _get_kwargs(
    id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/items/{id}/analysis".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ItemAnalysis:
    if response.status_code == 200:
        response_200 = ItemAnalysis.from_dict(response.json())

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
) -> Response[ErrorResponse | ItemAnalysis]:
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
) -> Response[ErrorResponse | ItemAnalysis]:
    """Read where an item's AI analysis stands

     Where the latest AI analysis of one of the seller's items stands (`PENDING`, `COMPLETED`, `FAILED`,
    or `NONE` when it was never analysed), with the item as it is now. The AI analysis fills in an item
    from its photos (title, description, brand, category, size, colors, condition…), as the app's
    analysis does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It
    runs in the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app.
    No style is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's
    styles (« Choix automatique »); the seller's default style is not applied. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemAnalysis]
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
) -> ErrorResponse | ItemAnalysis | None:
    """Read where an item's AI analysis stands

     Where the latest AI analysis of one of the seller's items stands (`PENDING`, `COMPLETED`, `FAILED`,
    or `NONE` when it was never analysed), with the item as it is now. The AI analysis fills in an item
    from its photos (title, description, brand, category, size, colors, condition…), as the app's
    analysis does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It
    runs in the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app.
    No style is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's
    styles (« Choix automatique »); the seller's default style is not applied. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemAnalysis
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | ItemAnalysis]:
    """Read where an item's AI analysis stands

     Where the latest AI analysis of one of the seller's items stands (`PENDING`, `COMPLETED`, `FAILED`,
    or `NONE` when it was never analysed), with the item as it is now. The AI analysis fills in an item
    from its photos (title, description, brand, category, size, colors, condition…), as the app's
    analysis does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It
    runs in the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app.
    No style is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's
    styles (« Choix automatique »); the seller's default style is not applied. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemAnalysis]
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
) -> ErrorResponse | ItemAnalysis | None:
    """Read where an item's AI analysis stands

     Where the latest AI analysis of one of the seller's items stands (`PENDING`, `COMPLETED`, `FAILED`,
    or `NONE` when it was never analysed), with the item as it is now. The AI analysis fills in an item
    from its photos (title, description, brand, category, size, colors, condition…), as the app's
    analysis does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It
    runs in the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app.
    No style is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's
    styles (« Choix automatique »); the seller's default style is not applied. Requires `items:read`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemAnalysis
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
