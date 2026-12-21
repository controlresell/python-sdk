from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.item_analysis import ItemAnalysis
from ...models.item_from_photos_request import ItemFromPhotosRequest
from ...types import Response


def _get_kwargs(
    *,
    body: ItemFromPhotosRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/items/analysis",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ItemAnalysis:
    if response.status_code == 201:
        response_201 = ItemAnalysis.from_dict(response.json())

        return response_201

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
) -> Response[ErrorResponse | ItemAnalysis]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ItemFromPhotosRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | ItemAnalysis]:
    """Create an item from its photos, filled in by the AI analysis

     Creates a new item in the seller's stock with these photos and starts its AI analysis, as the app's
    creation screen does: the answer is `PENDING` with the new item's `itemId`; read `GET
    /items/{id}/analysis` again until `COMPLETED` (the item is filled in) or `FAILED`. `photoIds` are
    files of the seller's library, in their order (`POST /files`, `POST /files/import`); one sent twice
    counts once. Nothing is created on a refusal. The item is written in the body's `language` (one of
    the app's: de, en, es, fr, it, nl, pl, pt; any other is a 400 `item_analysis_language_invalid`),
    else in the language the seller picked in the app. A seller who picked none and a body without
    `language` are refused before anything is started or counted (422
    `item_analysis_language_required`): ask the seller which language, then send it as `language`, with
    a new `Idempotency-Key`. `Accept-Language` is not read here. The AI analysis fills in an item from
    its photos (title, description, brand, category, size, colors, condition…), as the app's analysis
    does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It runs in
    the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app. No style
    is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's styles («
    Choix automatique »); the seller's default style is not applied. Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (ItemFromPhotosRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemAnalysis]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ItemFromPhotosRequest,
    idempotency_key: str,
) -> ErrorResponse | ItemAnalysis | None:
    """Create an item from its photos, filled in by the AI analysis

     Creates a new item in the seller's stock with these photos and starts its AI analysis, as the app's
    creation screen does: the answer is `PENDING` with the new item's `itemId`; read `GET
    /items/{id}/analysis` again until `COMPLETED` (the item is filled in) or `FAILED`. `photoIds` are
    files of the seller's library, in their order (`POST /files`, `POST /files/import`); one sent twice
    counts once. Nothing is created on a refusal. The item is written in the body's `language` (one of
    the app's: de, en, es, fr, it, nl, pl, pt; any other is a 400 `item_analysis_language_invalid`),
    else in the language the seller picked in the app. A seller who picked none and a body without
    `language` are refused before anything is started or counted (422
    `item_analysis_language_required`): ask the seller which language, then send it as `language`, with
    a new `Idempotency-Key`. `Accept-Language` is not read here. The AI analysis fills in an item from
    its photos (title, description, brand, category, size, colors, condition…), as the app's analysis
    does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It runs in
    the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app. No style
    is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's styles («
    Choix automatique »); the seller's default style is not applied. Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (ItemFromPhotosRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemAnalysis
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ItemFromPhotosRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | ItemAnalysis]:
    """Create an item from its photos, filled in by the AI analysis

     Creates a new item in the seller's stock with these photos and starts its AI analysis, as the app's
    creation screen does: the answer is `PENDING` with the new item's `itemId`; read `GET
    /items/{id}/analysis` again until `COMPLETED` (the item is filled in) or `FAILED`. `photoIds` are
    files of the seller's library, in their order (`POST /files`, `POST /files/import`); one sent twice
    counts once. Nothing is created on a refusal. The item is written in the body's `language` (one of
    the app's: de, en, es, fr, it, nl, pl, pt; any other is a 400 `item_analysis_language_invalid`),
    else in the language the seller picked in the app. A seller who picked none and a body without
    `language` are refused before anything is started or counted (422
    `item_analysis_language_required`): ask the seller which language, then send it as `language`, with
    a new `Idempotency-Key`. `Accept-Language` is not read here. The AI analysis fills in an item from
    its photos (title, description, brand, category, size, colors, condition…), as the app's analysis
    does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It runs in
    the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app. No style
    is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's styles («
    Choix automatique »); the seller's default style is not applied. Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (ItemFromPhotosRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemAnalysis]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ItemFromPhotosRequest,
    idempotency_key: str,
) -> ErrorResponse | ItemAnalysis | None:
    """Create an item from its photos, filled in by the AI analysis

     Creates a new item in the seller's stock with these photos and starts its AI analysis, as the app's
    creation screen does: the answer is `PENDING` with the new item's `itemId`; read `GET
    /items/{id}/analysis` again until `COMPLETED` (the item is filled in) or `FAILED`. `photoIds` are
    files of the seller's library, in their order (`POST /files`, `POST /files/import`); one sent twice
    counts once. Nothing is created on a refusal. The item is written in the body's `language` (one of
    the app's: de, en, es, fr, it, nl, pl, pt; any other is a 400 `item_analysis_language_invalid`),
    else in the language the seller picked in the app. A seller who picked none and a body without
    `language` are refused before anything is started or counted (422
    `item_analysis_language_required`): ask the seller which language, then send it as `language`, with
    a new `Idempotency-Key`. `Accept-Language` is not read here. The AI analysis fills in an item from
    its photos (title, description, brand, category, size, colors, condition…), as the app's analysis
    does, following the seller's AI analysis settings (`GET /items/ai-analysis-settings`). It runs in
    the background and counts as one of the plan's AI listings (`AI_LISTINGS`), as in the app. No style
    is applied unless `autoStyle` is true, which lets the analysis choose one of the seller's styles («
    Choix automatique »); the seller's default style is not applied. Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (ItemFromPhotosRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemAnalysis
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
