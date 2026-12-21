from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_analysis_settings import AiAnalysisSettings
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/items/ai-analysis-settings",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiAnalysisSettings | ErrorResponse:
    if response.status_code == 200:
        response_200 = AiAnalysisSettings.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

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
) -> Response[AiAnalysisSettings | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AiAnalysisSettings | ErrorResponse]:
    """Read the seller's AI analysis settings

     The seller's AI analysis settings, as « Analyse IA » shows them in the app. `instructions` is the
    seller's own instructions to the AI that fills in an item from its photos. `examplesSource` is where
    it takes its examples of titles and descriptions from: `ITEMS`, the seller's own recent items (the
    default), or `TEXT`, `titleExamples` and `descriptionExamples`. `leboncoinShortDescription` sends a
    short description, written by the AI, to Leboncoin when the item's Leboncoin tab has none of the
    seller's. A setting: it analyses nothing and spends no AI credit. Open to every API key, whatever
    its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiAnalysisSettings | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> AiAnalysisSettings | ErrorResponse | None:
    """Read the seller's AI analysis settings

     The seller's AI analysis settings, as « Analyse IA » shows them in the app. `instructions` is the
    seller's own instructions to the AI that fills in an item from its photos. `examplesSource` is where
    it takes its examples of titles and descriptions from: `ITEMS`, the seller's own recent items (the
    default), or `TEXT`, `titleExamples` and `descriptionExamples`. `leboncoinShortDescription` sends a
    short description, written by the AI, to Leboncoin when the item's Leboncoin tab has none of the
    seller's. A setting: it analyses nothing and spends no AI credit. Open to every API key, whatever
    its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiAnalysisSettings | ErrorResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AiAnalysisSettings | ErrorResponse]:
    """Read the seller's AI analysis settings

     The seller's AI analysis settings, as « Analyse IA » shows them in the app. `instructions` is the
    seller's own instructions to the AI that fills in an item from its photos. `examplesSource` is where
    it takes its examples of titles and descriptions from: `ITEMS`, the seller's own recent items (the
    default), or `TEXT`, `titleExamples` and `descriptionExamples`. `leboncoinShortDescription` sends a
    short description, written by the AI, to Leboncoin when the item's Leboncoin tab has none of the
    seller's. A setting: it analyses nothing and spends no AI credit. Open to every API key, whatever
    its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiAnalysisSettings | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> AiAnalysisSettings | ErrorResponse | None:
    """Read the seller's AI analysis settings

     The seller's AI analysis settings, as « Analyse IA » shows them in the app. `instructions` is the
    seller's own instructions to the AI that fills in an item from its photos. `examplesSource` is where
    it takes its examples of titles and descriptions from: `ITEMS`, the seller's own recent items (the
    default), or `TEXT`, `titleExamples` and `descriptionExamples`. `leboncoinShortDescription` sends a
    short description, written by the AI, to Leboncoin when the item's Leboncoin tab has none of the
    seller's. A setting: it analyses nothing and spends no AI credit. Open to every API key, whatever
    its scopes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiAnalysisSettings | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
