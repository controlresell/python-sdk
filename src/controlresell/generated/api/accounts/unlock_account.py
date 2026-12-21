from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/public/v1/accounts/{id}/lock".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorResponse:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | ErrorResponse]:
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
) -> Response[Any | ErrorResponse]:
    """Unlock a locked marketplace account

     Unlocks one of the seller's marketplace accounts whose `status` is `LOCKED`, exactly as the app's «
    unlock » button and the MCP tool `unlock_account` do. The account goes back to `CONNECTED` and
    ControlResell works on it again. If the marketplace really locked or banned it, the next connection
    locks it again. An account that is not `LOCKED` is refused (`409 account_not_locked`, its status in
    `params.status`), and so is an unlock while the seller's subscription is paused (`409
    subscriptions_paused`) or cannot be checked (`503 subscriptions_state_unavailable`): nothing is
    done. An account deleted while it was being unlocked is a `404 account_not_found`. When the
    connector was asked but the status of the account, still there, could not be saved, the answer is
    `500 account_status_not_saved`: read the account again before retrying. No `Idempotency-Key` is
    needed: a second call is a `409 account_not_locked`. Requires `accounts:write`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
) -> Any | ErrorResponse | None:
    """Unlock a locked marketplace account

     Unlocks one of the seller's marketplace accounts whose `status` is `LOCKED`, exactly as the app's «
    unlock » button and the MCP tool `unlock_account` do. The account goes back to `CONNECTED` and
    ControlResell works on it again. If the marketplace really locked or banned it, the next connection
    locks it again. An account that is not `LOCKED` is refused (`409 account_not_locked`, its status in
    `params.status`), and so is an unlock while the seller's subscription is paused (`409
    subscriptions_paused`) or cannot be checked (`503 subscriptions_state_unavailable`): nothing is
    done. An account deleted while it was being unlocked is a `404 account_not_found`. When the
    connector was asked but the status of the account, still there, could not be saved, the answer is
    `500 account_status_not_saved`: read the account again before retrying. No `Idempotency-Key` is
    needed: a second call is a `409 account_not_locked`. Requires `accounts:write`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | ErrorResponse]:
    """Unlock a locked marketplace account

     Unlocks one of the seller's marketplace accounts whose `status` is `LOCKED`, exactly as the app's «
    unlock » button and the MCP tool `unlock_account` do. The account goes back to `CONNECTED` and
    ControlResell works on it again. If the marketplace really locked or banned it, the next connection
    locks it again. An account that is not `LOCKED` is refused (`409 account_not_locked`, its status in
    `params.status`), and so is an unlock while the seller's subscription is paused (`409
    subscriptions_paused`) or cannot be checked (`503 subscriptions_state_unavailable`): nothing is
    done. An account deleted while it was being unlocked is a `404 account_not_found`. When the
    connector was asked but the status of the account, still there, could not be saved, the answer is
    `500 account_status_not_saved`: read the account again before retrying. No `Idempotency-Key` is
    needed: a second call is a `409 account_not_locked`. Requires `accounts:write`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
) -> Any | ErrorResponse | None:
    """Unlock a locked marketplace account

     Unlocks one of the seller's marketplace accounts whose `status` is `LOCKED`, exactly as the app's «
    unlock » button and the MCP tool `unlock_account` do. The account goes back to `CONNECTED` and
    ControlResell works on it again. If the marketplace really locked or banned it, the next connection
    locks it again. An account that is not `LOCKED` is refused (`409 account_not_locked`, its status in
    `params.status`), and so is an unlock while the seller's subscription is paused (`409
    subscriptions_paused`) or cannot be checked (`503 subscriptions_state_unavailable`): nothing is
    done. An account deleted while it was being unlocked is a `404 account_not_found`. When the
    connector was asked but the status of the account, still there, could not be saved, the answer is
    `500 account_status_not_saved`: read the account again before retrying. No `Idempotency-Key` is
    needed: a second call is a `409 account_not_locked`. Requires `accounts:write`.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
