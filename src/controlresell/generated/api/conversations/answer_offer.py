from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.answer_offer_request import AnswerOfferRequest
from ...models.error_response import ErrorResponse
from ...models.message import Message
from ...types import Response


def _get_kwargs(
    id: UUID,
    offer_id: UUID,
    *,
    body: AnswerOfferRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/public/v1/conversations/{id}/offers/{offer_id}".format(
            id=quote(str(id), safe=""),
            offer_id=quote(str(offer_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Message:
    if response.status_code == 200:
        response_200 = Message.from_dict(response.json())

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
) -> Response[ErrorResponse | Message]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    offer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AnswerOfferRequest,
) -> Response[ErrorResponse | Message]:
    """Accept or decline a buyer's offer

     Accepts (`accept: true`) or declines (`accept: false`) a buyer's offer in one of the seller's
    conversations, like the « Accepter » / « Refuser » buttons of the app. Accepting fixes the sale
    price at the offer's price; neither can be undone. The offer's status is written at once and the
    account's browser does it on the marketplace. `offerId` is the `offer.id` of a message of the
    conversation; only a buyer's offer still `PENDING` is answered: an offer already settled another way
    (the other answer, canceled, expired), or the seller's own, is a 409 `offer_not_pending`. The same
    answer sent again goes to the marketplace again, as from the app: this is how an answer whose job
    failed is retried. Requires `conversations:write`.

    Args:
        id (UUID):
        offer_id (UUID):
        body (AnswerOfferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Message]
    """

    kwargs = _get_kwargs(
        id=id,
        offer_id=offer_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    offer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AnswerOfferRequest,
) -> ErrorResponse | Message | None:
    """Accept or decline a buyer's offer

     Accepts (`accept: true`) or declines (`accept: false`) a buyer's offer in one of the seller's
    conversations, like the « Accepter » / « Refuser » buttons of the app. Accepting fixes the sale
    price at the offer's price; neither can be undone. The offer's status is written at once and the
    account's browser does it on the marketplace. `offerId` is the `offer.id` of a message of the
    conversation; only a buyer's offer still `PENDING` is answered: an offer already settled another way
    (the other answer, canceled, expired), or the seller's own, is a 409 `offer_not_pending`. The same
    answer sent again goes to the marketplace again, as from the app: this is how an answer whose job
    failed is retried. Requires `conversations:write`.

    Args:
        id (UUID):
        offer_id (UUID):
        body (AnswerOfferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Message
    """

    return sync_detailed(
        id=id,
        offer_id=offer_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    offer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AnswerOfferRequest,
) -> Response[ErrorResponse | Message]:
    """Accept or decline a buyer's offer

     Accepts (`accept: true`) or declines (`accept: false`) a buyer's offer in one of the seller's
    conversations, like the « Accepter » / « Refuser » buttons of the app. Accepting fixes the sale
    price at the offer's price; neither can be undone. The offer's status is written at once and the
    account's browser does it on the marketplace. `offerId` is the `offer.id` of a message of the
    conversation; only a buyer's offer still `PENDING` is answered: an offer already settled another way
    (the other answer, canceled, expired), or the seller's own, is a 409 `offer_not_pending`. The same
    answer sent again goes to the marketplace again, as from the app: this is how an answer whose job
    failed is retried. Requires `conversations:write`.

    Args:
        id (UUID):
        offer_id (UUID):
        body (AnswerOfferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Message]
    """

    kwargs = _get_kwargs(
        id=id,
        offer_id=offer_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    offer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AnswerOfferRequest,
) -> ErrorResponse | Message | None:
    """Accept or decline a buyer's offer

     Accepts (`accept: true`) or declines (`accept: false`) a buyer's offer in one of the seller's
    conversations, like the « Accepter » / « Refuser » buttons of the app. Accepting fixes the sale
    price at the offer's price; neither can be undone. The offer's status is written at once and the
    account's browser does it on the marketplace. `offerId` is the `offer.id` of a message of the
    conversation; only a buyer's offer still `PENDING` is answered: an offer already settled another way
    (the other answer, canceled, expired), or the seller's own, is a 409 `offer_not_pending`. The same
    answer sent again goes to the marketplace again, as from the app: this is how an answer whose job
    failed is retried. Requires `conversations:write`.

    Args:
        id (UUID):
        offer_id (UUID):
        body (AnswerOfferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Message
    """

    return (
        await asyncio_detailed(
            id=id,
            offer_id=offer_id,
            client=client,
            body=body,
        )
    ).parsed
