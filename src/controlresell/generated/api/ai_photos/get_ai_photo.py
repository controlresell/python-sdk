from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_photo import AiPhoto
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/ai-photos/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiPhoto | ErrorResponse:
    if response.status_code == 200:
        response_200 = AiPhoto.from_dict(response.json())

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
) -> Response[AiPhoto | ErrorResponse]:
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
) -> Response[AiPhoto | ErrorResponse]:
    """Read an AI photo

     One AI photo and where it stands: read it again until it is `DELIVERED` or `FAILED`. AI photos are
    the app's « Photos IA »: one of the item's photos redone by AI (cut out, set on a background,
    worn…), paid with the seller's AI credits exactly as in the app, on top of the call's own price: the
    price of each type is in `GET /ai-photos/offer`, a photo that ends without a result gives its
    credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPhoto | ErrorResponse]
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
) -> AiPhoto | ErrorResponse | None:
    """Read an AI photo

     One AI photo and where it stands: read it again until it is `DELIVERED` or `FAILED`. AI photos are
    the app's « Photos IA »: one of the item's photos redone by AI (cut out, set on a background,
    worn…), paid with the seller's AI credits exactly as in the app, on top of the call's own price: the
    price of each type is in `GET /ai-photos/offer`, a photo that ends without a result gives its
    credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPhoto | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AiPhoto | ErrorResponse]:
    """Read an AI photo

     One AI photo and where it stands: read it again until it is `DELIVERED` or `FAILED`. AI photos are
    the app's « Photos IA »: one of the item's photos redone by AI (cut out, set on a background,
    worn…), paid with the seller's AI credits exactly as in the app, on top of the call's own price: the
    price of each type is in `GET /ai-photos/offer`, a photo that ends without a result gives its
    credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPhoto | ErrorResponse]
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
) -> AiPhoto | ErrorResponse | None:
    """Read an AI photo

     One AI photo and where it stands: read it again until it is `DELIVERED` or `FAILED`. AI photos are
    the app's « Photos IA »: one of the item's photos redone by AI (cut out, set on a background,
    worn…), paid with the seller's AI credits exactly as in the app, on top of the call's own price: the
    price of each type is in `GET /ai-photos/offer`, a photo that ends without a result gives its
    credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPhoto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
