from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.subscription import Subscription
from ...models.subscription_cancellation_request import SubscriptionCancellationRequest
from ...types import Response


def _get_kwargs(
    *,
    body: SubscriptionCancellationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/public/v1/subscription/cancellation",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Subscription:
    if response.status_code == 200:
        response_200 = Subscription.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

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
) -> Response[ErrorResponse | Subscription]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionCancellationRequest,
) -> Response[ErrorResponse | Subscription]:
    """Cancel the subscription at the end of the period paid

     Cancels the seller's subscription as the app's cancellation confirms it, with the reason the seller
    picked: it ends at the end of the period paid (during a pause, just before the planned resume), the
    accounts keep running until then, and a confirmation e-mail is sent. Nothing is refunded, no
    discount is offered. `DELETE /subscription/cancellation` withdraws it until that date. Sent again
    while it is set, it changes nothing. Refused like on the app's Subscription page, nothing changed:
    409 `subscriptions_none` (no live subscription), `subscriptions_contact_support` (several). Also 409
    `subscriptions_request_in_progress` (another subscription request of the seller is running: ask
    again) and `subscriptions_period_end_unsettled` (the new billing cycle is still being created: ask
    again in a minute). The answer is the subscription as `GET /subscription` reads it after the change.
    Requires `subscription:write`.

    Args:
        body (SubscriptionCancellationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Subscription]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionCancellationRequest,
) -> ErrorResponse | Subscription | None:
    """Cancel the subscription at the end of the period paid

     Cancels the seller's subscription as the app's cancellation confirms it, with the reason the seller
    picked: it ends at the end of the period paid (during a pause, just before the planned resume), the
    accounts keep running until then, and a confirmation e-mail is sent. Nothing is refunded, no
    discount is offered. `DELETE /subscription/cancellation` withdraws it until that date. Sent again
    while it is set, it changes nothing. Refused like on the app's Subscription page, nothing changed:
    409 `subscriptions_none` (no live subscription), `subscriptions_contact_support` (several). Also 409
    `subscriptions_request_in_progress` (another subscription request of the seller is running: ask
    again) and `subscriptions_period_end_unsettled` (the new billing cycle is still being created: ask
    again in a minute). The answer is the subscription as `GET /subscription` reads it after the change.
    Requires `subscription:write`.

    Args:
        body (SubscriptionCancellationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Subscription
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionCancellationRequest,
) -> Response[ErrorResponse | Subscription]:
    """Cancel the subscription at the end of the period paid

     Cancels the seller's subscription as the app's cancellation confirms it, with the reason the seller
    picked: it ends at the end of the period paid (during a pause, just before the planned resume), the
    accounts keep running until then, and a confirmation e-mail is sent. Nothing is refunded, no
    discount is offered. `DELETE /subscription/cancellation` withdraws it until that date. Sent again
    while it is set, it changes nothing. Refused like on the app's Subscription page, nothing changed:
    409 `subscriptions_none` (no live subscription), `subscriptions_contact_support` (several). Also 409
    `subscriptions_request_in_progress` (another subscription request of the seller is running: ask
    again) and `subscriptions_period_end_unsettled` (the new billing cycle is still being created: ask
    again in a minute). The answer is the subscription as `GET /subscription` reads it after the change.
    Requires `subscription:write`.

    Args:
        body (SubscriptionCancellationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Subscription]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionCancellationRequest,
) -> ErrorResponse | Subscription | None:
    """Cancel the subscription at the end of the period paid

     Cancels the seller's subscription as the app's cancellation confirms it, with the reason the seller
    picked: it ends at the end of the period paid (during a pause, just before the planned resume), the
    accounts keep running until then, and a confirmation e-mail is sent. Nothing is refunded, no
    discount is offered. `DELETE /subscription/cancellation` withdraws it until that date. Sent again
    while it is set, it changes nothing. Refused like on the app's Subscription page, nothing changed:
    409 `subscriptions_none` (no live subscription), `subscriptions_contact_support` (several). Also 409
    `subscriptions_request_in_progress` (another subscription request of the seller is running: ask
    again) and `subscriptions_period_end_unsettled` (the new billing cycle is still being created: ask
    again in a minute). The answer is the subscription as `GET /subscription` reads it after the change.
    Requires `subscription:write`.

    Args:
        body (SubscriptionCancellationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Subscription
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
