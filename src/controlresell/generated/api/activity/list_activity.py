import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.activity_page import ActivityPage
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    kinds: list[str] | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_kinds: list[str] | Unset = UNSET
    if not isinstance(kinds, Unset):
        json_kinds = kinds

    params["kinds"] = json_kinds

    json_account_id: str | Unset = UNSET
    if not isinstance(account_id, Unset):
        json_account_id = str(account_id)
    params["accountId"] = json_account_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/public/v1/activity",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ActivityPage | ErrorResponse:
    if response.status_code == 200:
        response_200 = ActivityPage.from_dict(response.json())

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
) -> Response[ActivityPage | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    kinds: list[str] | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
) -> Response[ActivityPage | ErrorResponse]:
    """What ControlResell did and plans on the seller's accounts

     The activity feed of the app, the most recent first, one page at a time: each publication,
    republication, price drop, update, deletion and boost, each message, offer and read of the favorites
    or conversations, done, planned, late, failed or canceled, with why. The window is the last 7 days
    and the day to come by default, 8 days at most, within the last 31 days and the next 31. Requires
    `items:read`; the messages also need `conversations:read` and the sales `orders:read`: without them,
    they are left out unless named in `kinds`, which is then a 403.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        kinds (list[str] | Unset):
        account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActivityPage | ErrorResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        from_=from_,
        to=to,
        kinds=kinds,
        account_id=account_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    kinds: list[str] | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
) -> ActivityPage | ErrorResponse | None:
    """What ControlResell did and plans on the seller's accounts

     The activity feed of the app, the most recent first, one page at a time: each publication,
    republication, price drop, update, deletion and boost, each message, offer and read of the favorites
    or conversations, done, planned, late, failed or canceled, with why. The window is the last 7 days
    and the day to come by default, 8 days at most, within the last 31 days and the next 31. Requires
    `items:read`; the messages also need `conversations:read` and the sales `orders:read`: without them,
    they are left out unless named in `kinds`, which is then a 403.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        kinds (list[str] | Unset):
        account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActivityPage | ErrorResponse
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        from_=from_,
        to=to,
        kinds=kinds,
        account_id=account_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    kinds: list[str] | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
) -> Response[ActivityPage | ErrorResponse]:
    """What ControlResell did and plans on the seller's accounts

     The activity feed of the app, the most recent first, one page at a time: each publication,
    republication, price drop, update, deletion and boost, each message, offer and read of the favorites
    or conversations, done, planned, late, failed or canceled, with why. The window is the last 7 days
    and the day to come by default, 8 days at most, within the last 31 days and the next 31. Requires
    `items:read`; the messages also need `conversations:read` and the sales `orders:read`: without them,
    they are left out unless named in `kinds`, which is then a 403.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        kinds (list[str] | Unset):
        account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActivityPage | ErrorResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        from_=from_,
        to=to,
        kinds=kinds,
        account_id=account_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    kinds: list[str] | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
) -> ActivityPage | ErrorResponse | None:
    """What ControlResell did and plans on the seller's accounts

     The activity feed of the app, the most recent first, one page at a time: each publication,
    republication, price drop, update, deletion and boost, each message, offer and read of the favorites
    or conversations, done, planned, late, failed or canceled, with why. The window is the last 7 days
    and the day to come by default, 8 days at most, within the last 31 days and the next 31. Requires
    `items:read`; the messages also need `conversations:read` and the sales `orders:read`: without them,
    they are left out unless named in `kinds`, which is then a 403.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        kinds (list[str] | Unset):
        account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActivityPage | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            from_=from_,
            to=to,
            kinds=kinds,
            account_id=account_id,
        )
    ).parsed
