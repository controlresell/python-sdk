from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_photo import AiPhoto
from ...models.ai_photo_create_request import AiPhotoCreateRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AiPhotoCreateRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/ai-photos",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiPhoto | ErrorResponse:
    if response.status_code == 202:
        response_202 = AiPhoto.from_dict(response.json())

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
) -> Response[AiPhoto | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AiPhotoCreateRequest,
    idempotency_key: str,
) -> Response[AiPhoto | ErrorResponse]:
    """Make an AI photo of an item

     Asks for an AI photo of one of the item's photos, like the app's « Photos IA » screen: its credits
    are debited now and the photo is made in the background. The answer is `SENT`: read `GET /ai-
    photos/{id}` again a few seconds later, until `DELIVERED` (then keep or discard it) or `FAILED`
    (credits given back). AI photos are the app's « Photos IA »: one of the item's photos redone by AI
    (cut out, set on a background, worn…), paid with the seller's AI credits exactly as in the app, on
    top of the call's own price: the price of each type is in `GET /ai-photos/offer`, a photo that ends
    without a result gives its credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (AiPhotoCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPhoto | ErrorResponse]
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
    body: AiPhotoCreateRequest,
    idempotency_key: str,
) -> AiPhoto | ErrorResponse | None:
    """Make an AI photo of an item

     Asks for an AI photo of one of the item's photos, like the app's « Photos IA » screen: its credits
    are debited now and the photo is made in the background. The answer is `SENT`: read `GET /ai-
    photos/{id}` again a few seconds later, until `DELIVERED` (then keep or discard it) or `FAILED`
    (credits given back). AI photos are the app's « Photos IA »: one of the item's photos redone by AI
    (cut out, set on a background, worn…), paid with the seller's AI credits exactly as in the app, on
    top of the call's own price: the price of each type is in `GET /ai-photos/offer`, a photo that ends
    without a result gives its credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (AiPhotoCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPhoto | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AiPhotoCreateRequest,
    idempotency_key: str,
) -> Response[AiPhoto | ErrorResponse]:
    """Make an AI photo of an item

     Asks for an AI photo of one of the item's photos, like the app's « Photos IA » screen: its credits
    are debited now and the photo is made in the background. The answer is `SENT`: read `GET /ai-
    photos/{id}` again a few seconds later, until `DELIVERED` (then keep or discard it) or `FAILED`
    (credits given back). AI photos are the app's « Photos IA »: one of the item's photos redone by AI
    (cut out, set on a background, worn…), paid with the seller's AI credits exactly as in the app, on
    top of the call's own price: the price of each type is in `GET /ai-photos/offer`, a photo that ends
    without a result gives its credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (AiPhotoCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPhoto | ErrorResponse]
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
    body: AiPhotoCreateRequest,
    idempotency_key: str,
) -> AiPhoto | ErrorResponse | None:
    """Make an AI photo of an item

     Asks for an AI photo of one of the item's photos, like the app's « Photos IA » screen: its credits
    are debited now and the photo is made in the background. The answer is `SENT`: read `GET /ai-
    photos/{id}` again a few seconds later, until `DELIVERED` (then keep or discard it) or `FAILED`
    (credits given back). AI photos are the app's « Photos IA »: one of the item's photos redone by AI
    (cut out, set on a background, worn…), paid with the seller's AI credits exactly as in the app, on
    top of the call's own price: the price of each type is in `GET /ai-photos/offer`, a photo that ends
    without a result gives its credits back, and without enough credits nothing is made nor charged (402
    `ai_photos_not_enough_credits`). The seller accepts once, in the app, that their photos are
    processed by our AI partners: until then a 409 `ai_photos_consent_required`. A photo made is only
    proposed: it reaches the item once kept (`POST /ai-photos/{id}/keep`). Requires `items:write` and an
    `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (AiPhotoCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPhoto | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
