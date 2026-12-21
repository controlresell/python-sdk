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
        "url": "/api/public/v1/accounts/{id}/restriction".format(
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
    """Lift the listing restriction of a marketplace account

     Lifts the listing restriction ControlResell still holds on one of the seller's marketplace accounts
    (`restrictedUntil` in the future), exactly as the app's « lift the restriction » button and the MCP
    tool `clear_account_restriction` do, when the marketplace has already lifted it on its side (an
    appeal won, say). Publishing resumes on the account if its `status` is `CONNECTED`: lifting it
    reconnects nothing. If the marketplace still restricts it, the next publication fails and the
    restriction comes back on its own. No restriction running (none, or a `restrictedUntil` already
    past) is refused (`409 account_not_restricted`), nothing written. No `Idempotency-Key` is needed: a
    second call is that 409. Requires `accounts:write`.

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
    """Lift the listing restriction of a marketplace account

     Lifts the listing restriction ControlResell still holds on one of the seller's marketplace accounts
    (`restrictedUntil` in the future), exactly as the app's « lift the restriction » button and the MCP
    tool `clear_account_restriction` do, when the marketplace has already lifted it on its side (an
    appeal won, say). Publishing resumes on the account if its `status` is `CONNECTED`: lifting it
    reconnects nothing. If the marketplace still restricts it, the next publication fails and the
    restriction comes back on its own. No restriction running (none, or a `restrictedUntil` already
    past) is refused (`409 account_not_restricted`), nothing written. No `Idempotency-Key` is needed: a
    second call is that 409. Requires `accounts:write`.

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
    """Lift the listing restriction of a marketplace account

     Lifts the listing restriction ControlResell still holds on one of the seller's marketplace accounts
    (`restrictedUntil` in the future), exactly as the app's « lift the restriction » button and the MCP
    tool `clear_account_restriction` do, when the marketplace has already lifted it on its side (an
    appeal won, say). Publishing resumes on the account if its `status` is `CONNECTED`: lifting it
    reconnects nothing. If the marketplace still restricts it, the next publication fails and the
    restriction comes back on its own. No restriction running (none, or a `restrictedUntil` already
    past) is refused (`409 account_not_restricted`), nothing written. No `Idempotency-Key` is needed: a
    second call is that 409. Requires `accounts:write`.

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
    """Lift the listing restriction of a marketplace account

     Lifts the listing restriction ControlResell still holds on one of the seller's marketplace accounts
    (`restrictedUntil` in the future), exactly as the app's « lift the restriction » button and the MCP
    tool `clear_account_restriction` do, when the marketplace has already lifted it on its side (an
    appeal won, say). Publishing resumes on the account if its `status` is `CONNECTED`: lifting it
    reconnects nothing. If the marketplace still restricts it, the next publication fails and the
    restriction comes back on its own. No restriction running (none, or a `restrictedUntil` already
    past) is refused (`409 account_not_restricted`), nothing written. No `Idempotency-Key` is needed: a
    second call is that 409. Requires `accounts:write`.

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
