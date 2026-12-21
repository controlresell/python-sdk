from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.cancel_action_request import CancelActionRequest
from ...models.canceled_action import CanceledAction
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: int,
    *,
    body: CancelActionRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/items/{id}/cancel".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CanceledAction | ErrorResponse:
    if response.status_code == 200:
        response_200 = CanceledAction.from_dict(response.json())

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
) -> Response[CanceledAction | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelActionRequest,
    idempotency_key: str,
) -> Response[CanceledAction | ErrorResponse]:
    """Cancel an action still pending on an item

     Cancels the steps of one action still pending on the given accounts for one item of the seller's
    stock, as the seller's « Annuler » in the app and the MCP tool `cancel_item_action` do: a scheduled
    publication (`PUBLISH`), republication (`REPUBLISH`), price drop or other change of the listings
    (`UPDATE`), or listing deletion (`DELETE`); `action` is one of PUBLISH, REPUBLISH, UPDATE, DELETE. A
    step that already has its result is not canceled. The answer says on which accounts steps were
    canceled and how many; nothing pending is not an error (`canceled: 0`). An account since removed
    from ControlResell may be named. Requires `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (CancelActionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CanceledAction | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelActionRequest,
    idempotency_key: str,
) -> CanceledAction | ErrorResponse | None:
    """Cancel an action still pending on an item

     Cancels the steps of one action still pending on the given accounts for one item of the seller's
    stock, as the seller's « Annuler » in the app and the MCP tool `cancel_item_action` do: a scheduled
    publication (`PUBLISH`), republication (`REPUBLISH`), price drop or other change of the listings
    (`UPDATE`), or listing deletion (`DELETE`); `action` is one of PUBLISH, REPUBLISH, UPDATE, DELETE. A
    step that already has its result is not canceled. The answer says on which accounts steps were
    canceled and how many; nothing pending is not an error (`canceled: 0`). An account since removed
    from ControlResell may be named. Requires `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (CancelActionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CanceledAction | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelActionRequest,
    idempotency_key: str,
) -> Response[CanceledAction | ErrorResponse]:
    """Cancel an action still pending on an item

     Cancels the steps of one action still pending on the given accounts for one item of the seller's
    stock, as the seller's « Annuler » in the app and the MCP tool `cancel_item_action` do: a scheduled
    publication (`PUBLISH`), republication (`REPUBLISH`), price drop or other change of the listings
    (`UPDATE`), or listing deletion (`DELETE`); `action` is one of PUBLISH, REPUBLISH, UPDATE, DELETE. A
    step that already has its result is not canceled. The answer says on which accounts steps were
    canceled and how many; nothing pending is not an error (`canceled: 0`). An account since removed
    from ControlResell may be named. Requires `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (CancelActionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CanceledAction | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CancelActionRequest,
    idempotency_key: str,
) -> CanceledAction | ErrorResponse | None:
    """Cancel an action still pending on an item

     Cancels the steps of one action still pending on the given accounts for one item of the seller's
    stock, as the seller's « Annuler » in the app and the MCP tool `cancel_item_action` do: a scheduled
    publication (`PUBLISH`), republication (`REPUBLISH`), price drop or other change of the listings
    (`UPDATE`), or listing deletion (`DELETE`); `action` is one of PUBLISH, REPUBLISH, UPDATE, DELETE. A
    step that already has its result is not canceled. The answer says on which accounts steps were
    canceled and how many; nothing pending is not an error (`canceled: 0`). An account since removed
    from ControlResell may be named. Requires `items:write` and an `Idempotency-Key`.

    Args:
        id (int):
        idempotency_key (str):
        body (CancelActionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CanceledAction | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
