from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response


def _get_kwargs(
    id: UUID,
    *,
    name: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["name"] = name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/public/v1/accounts/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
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
    name: str,
) -> Response[Any | ErrorResponse]:
    """Delete a marketplace account

     Deletes one of the seller's marketplace accounts from ControlResell, exactly as the app's «
    Supprimer » on the accounts screen and the MCP tool `delete_account` do. `name` must be the
    account's `name` as `GET /accounts/{id}` gives it, letter for letter and case included (spaces
    around it ignored): absent or written otherwise, nothing is deleted (`422 account_name_mismatch`).
    An account without a name, or with the same name as another of the seller's accounts on the same
    platform, is not deleted this way (`422 account_name_not_distinct`): the seller deletes it in the
    app. It cannot be undone: ControlResell no longer publishes, republishes nor answers anything on the
    account, and its scheduled publications and republications are cancelled (the transfers of its items
    to another account are kept); its listings stay online on the marketplace, but the stock and the
    statistics no longer follow them; its items stay in the stock and can be transferred to another
    account. Connecting the account again makes a new account. No `Idempotency-Key` is needed: a second
    call is a 404. Requires `accounts:delete`.

    Args:
        id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        name=name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    name: str,
) -> Any | ErrorResponse | None:
    """Delete a marketplace account

     Deletes one of the seller's marketplace accounts from ControlResell, exactly as the app's «
    Supprimer » on the accounts screen and the MCP tool `delete_account` do. `name` must be the
    account's `name` as `GET /accounts/{id}` gives it, letter for letter and case included (spaces
    around it ignored): absent or written otherwise, nothing is deleted (`422 account_name_mismatch`).
    An account without a name, or with the same name as another of the seller's accounts on the same
    platform, is not deleted this way (`422 account_name_not_distinct`): the seller deletes it in the
    app. It cannot be undone: ControlResell no longer publishes, republishes nor answers anything on the
    account, and its scheduled publications and republications are cancelled (the transfers of its items
    to another account are kept); its listings stay online on the marketplace, but the stock and the
    statistics no longer follow them; its items stay in the stock and can be transferred to another
    account. Connecting the account again makes a new account. No `Idempotency-Key` is needed: a second
    call is a 404. Requires `accounts:delete`.

    Args:
        id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        name=name,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    name: str,
) -> Response[Any | ErrorResponse]:
    """Delete a marketplace account

     Deletes one of the seller's marketplace accounts from ControlResell, exactly as the app's «
    Supprimer » on the accounts screen and the MCP tool `delete_account` do. `name` must be the
    account's `name` as `GET /accounts/{id}` gives it, letter for letter and case included (spaces
    around it ignored): absent or written otherwise, nothing is deleted (`422 account_name_mismatch`).
    An account without a name, or with the same name as another of the seller's accounts on the same
    platform, is not deleted this way (`422 account_name_not_distinct`): the seller deletes it in the
    app. It cannot be undone: ControlResell no longer publishes, republishes nor answers anything on the
    account, and its scheduled publications and republications are cancelled (the transfers of its items
    to another account are kept); its listings stay online on the marketplace, but the stock and the
    statistics no longer follow them; its items stay in the stock and can be transferred to another
    account. Connecting the account again makes a new account. No `Idempotency-Key` is needed: a second
    call is a 404. Requires `accounts:delete`.

    Args:
        id (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        name=name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    name: str,
) -> Any | ErrorResponse | None:
    """Delete a marketplace account

     Deletes one of the seller's marketplace accounts from ControlResell, exactly as the app's «
    Supprimer » on the accounts screen and the MCP tool `delete_account` do. `name` must be the
    account's `name` as `GET /accounts/{id}` gives it, letter for letter and case included (spaces
    around it ignored): absent or written otherwise, nothing is deleted (`422 account_name_mismatch`).
    An account without a name, or with the same name as another of the seller's accounts on the same
    platform, is not deleted this way (`422 account_name_not_distinct`): the seller deletes it in the
    app. It cannot be undone: ControlResell no longer publishes, republishes nor answers anything on the
    account, and its scheduled publications and republications are cancelled (the transfers of its items
    to another account are kept); its listings stay online on the marketplace, but the stock and the
    statistics no longer follow them; its items stay in the stock and can be transferred to another
    account. Connecting the account again makes a new account. No `Idempotency-Key` is needed: a second
    call is a 404. Requires `accounts:delete`.

    Args:
        id (UUID):
        name (str):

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
            name=name,
        )
    ).parsed
