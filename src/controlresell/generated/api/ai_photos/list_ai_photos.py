from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_photo_page import AiPhotoPage
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    item_id: int,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["itemId"] = item_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/ai-photos",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiPhotoPage | ErrorResponse:
    if response.status_code == 200:
        response_200 = AiPhotoPage.from_dict(response.json())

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
) -> Response[AiPhotoPage | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    item_id: int,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[AiPhotoPage | ErrorResponse]:
    """List an item's AI photos

     The AI photos asked for an item, the newest first, one page at a time, as the app's « Photos IA »
    screen lists them: the item's 200 newest AI photos at most. AI photos are the app's « Photos IA »:
    one of the item's photos redone by AI (cut out, set on a background, worn…), paid with the seller's
    AI credits exactly as in the app, on top of the call's own price: the price of each type is in `GET
    /ai-photos/offer`, a photo that ends without a result gives its credits back, and without enough
    credits nothing is made nor charged (402 `ai_photos_not_enough_credits`). The seller accepts once,
    in the app, that their photos are processed by our AI partners: until then a 409
    `ai_photos_consent_required`. A photo made is only proposed: it reaches the item once kept (`POST
    /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        item_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPhotoPage | ErrorResponse]
    """

    kwargs = _get_kwargs(
        item_id=item_id,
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
    item_id: int,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> AiPhotoPage | ErrorResponse | None:
    """List an item's AI photos

     The AI photos asked for an item, the newest first, one page at a time, as the app's « Photos IA »
    screen lists them: the item's 200 newest AI photos at most. AI photos are the app's « Photos IA »:
    one of the item's photos redone by AI (cut out, set on a background, worn…), paid with the seller's
    AI credits exactly as in the app, on top of the call's own price: the price of each type is in `GET
    /ai-photos/offer`, a photo that ends without a result gives its credits back, and without enough
    credits nothing is made nor charged (402 `ai_photos_not_enough_credits`). The seller accepts once,
    in the app, that their photos are processed by our AI partners: until then a 409
    `ai_photos_consent_required`. A photo made is only proposed: it reaches the item once kept (`POST
    /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        item_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPhotoPage | ErrorResponse
    """

    return sync_detailed(
        client=client,
        item_id=item_id,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    item_id: int,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[AiPhotoPage | ErrorResponse]:
    """List an item's AI photos

     The AI photos asked for an item, the newest first, one page at a time, as the app's « Photos IA »
    screen lists them: the item's 200 newest AI photos at most. AI photos are the app's « Photos IA »:
    one of the item's photos redone by AI (cut out, set on a background, worn…), paid with the seller's
    AI credits exactly as in the app, on top of the call's own price: the price of each type is in `GET
    /ai-photos/offer`, a photo that ends without a result gives its credits back, and without enough
    credits nothing is made nor charged (402 `ai_photos_not_enough_credits`). The seller accepts once,
    in the app, that their photos are processed by our AI partners: until then a 409
    `ai_photos_consent_required`. A photo made is only proposed: it reaches the item once kept (`POST
    /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        item_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPhotoPage | ErrorResponse]
    """

    kwargs = _get_kwargs(
        item_id=item_id,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    item_id: int,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> AiPhotoPage | ErrorResponse | None:
    """List an item's AI photos

     The AI photos asked for an item, the newest first, one page at a time, as the app's « Photos IA »
    screen lists them: the item's 200 newest AI photos at most. AI photos are the app's « Photos IA »:
    one of the item's photos redone by AI (cut out, set on a background, worn…), paid with the seller's
    AI credits exactly as in the app, on top of the call's own price: the price of each type is in `GET
    /ai-photos/offer`, a photo that ends without a result gives its credits back, and without enough
    credits nothing is made nor charged (402 `ai_photos_not_enough_credits`). The seller accepts once,
    in the app, that their photos are processed by our AI partners: until then a 409
    `ai_photos_consent_required`. A photo made is only proposed: it reaches the item once kept (`POST
    /ai-photos/{id}/keep`). Requires `items:read`.

    Args:
        item_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPhotoPage | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            item_id=item_id,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
