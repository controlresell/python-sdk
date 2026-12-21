from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.item_price_estimation import ItemPriceEstimation
from ...models.item_price_simulation_request import ItemPriceSimulationRequest
from ...types import Response


def _get_kwargs(
    id: int,
    *,
    body: ItemPriceSimulationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/items/{id}/price-estimation/simulate".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ItemPriceEstimation:
    if response.status_code == 200:
        response_200 = ItemPriceEstimation.from_dict(response.json())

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
) -> Response[ErrorResponse | ItemPriceEstimation]:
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
    body: ItemPriceSimulationRequest,
) -> Response[ErrorResponse | ItemPriceEstimation]:
    """Simulate the suggested price of an item with other values

     What the app's price simulator shows while the seller changes the item's form: the suggested price
    of the item if its condition, brand, size, category, colors, photo count, text or prices were those
    of the body. A JSON merge patch: a field left out keeps the saved value, a field set to `null` is
    cleared (not `name`, `colorIds` nor `photoCount`). Nothing is saved on the item. The answer is the
    one of `GET /items/{id}/price-estimation`: predictions, not promises; `estimation` is `null` when
    there is nothing to suggest. Amounts are in the seller's currency. Requires `items:read`; no
    `Idempotency-Key`.

    Args:
        id (int):
        body (ItemPriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemPriceEstimation]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ItemPriceSimulationRequest,
) -> ErrorResponse | ItemPriceEstimation | None:
    """Simulate the suggested price of an item with other values

     What the app's price simulator shows while the seller changes the item's form: the suggested price
    of the item if its condition, brand, size, category, colors, photo count, text or prices were those
    of the body. A JSON merge patch: a field left out keeps the saved value, a field set to `null` is
    cleared (not `name`, `colorIds` nor `photoCount`). Nothing is saved on the item. The answer is the
    one of `GET /items/{id}/price-estimation`: predictions, not promises; `estimation` is `null` when
    there is nothing to suggest. Amounts are in the seller's currency. Requires `items:read`; no
    `Idempotency-Key`.

    Args:
        id (int):
        body (ItemPriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemPriceEstimation
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ItemPriceSimulationRequest,
) -> Response[ErrorResponse | ItemPriceEstimation]:
    """Simulate the suggested price of an item with other values

     What the app's price simulator shows while the seller changes the item's form: the suggested price
    of the item if its condition, brand, size, category, colors, photo count, text or prices were those
    of the body. A JSON merge patch: a field left out keeps the saved value, a field set to `null` is
    cleared (not `name`, `colorIds` nor `photoCount`). Nothing is saved on the item. The answer is the
    one of `GET /items/{id}/price-estimation`: predictions, not promises; `estimation` is `null` when
    there is nothing to suggest. Amounts are in the seller's currency. Requires `items:read`; no
    `Idempotency-Key`.

    Args:
        id (int):
        body (ItemPriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ItemPriceEstimation]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ItemPriceSimulationRequest,
) -> ErrorResponse | ItemPriceEstimation | None:
    """Simulate the suggested price of an item with other values

     What the app's price simulator shows while the seller changes the item's form: the suggested price
    of the item if its condition, brand, size, category, colors, photo count, text or prices were those
    of the body. A JSON merge patch: a field left out keeps the saved value, a field set to `null` is
    cleared (not `name`, `colorIds` nor `photoCount`). Nothing is saved on the item. The answer is the
    one of `GET /items/{id}/price-estimation`: predictions, not promises; `estimation` is `null` when
    there is nothing to suggest. Amounts are in the seller's currency. Requires `items:read`; no
    `Idempotency-Key`.

    Args:
        id (int):
        body (ItemPriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ItemPriceEstimation
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
