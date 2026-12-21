from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.purchase_price_application import PurchasePriceApplication
from ...models.purchase_price_application_request import PurchasePriceApplicationRequest
from ...types import Response


def _get_kwargs(
    *,
    body: PurchasePriceApplicationRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/items/purchase-prices/apply",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PurchasePriceApplication:
    if response.status_code == 200:
        response_200 = PurchasePriceApplication.from_dict(response.json())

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
) -> Response[ErrorResponse | PurchasePriceApplication]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PurchasePriceApplicationRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | PurchasePriceApplication]:
    """Apply a purchase-price grid, on chosen items or the next batch

     Writes a grid's prices and reads the items back: either `itemIds` (1 to 50 chosen items, a test:
    each one with its price before and after, or why it was skipped) or the next batch of `batchSize`
    items (1 to 500, default 200, the items to set taken by id). `remaining` says how many are left:
    send the same grid again until it is 0. Since only empty prices are written, a run stopped halfway
    resumes exactly where it stopped and never writes an item twice. `errors` lists the items written
    but not read back with their rule's price. The rules are checked in order and the first that matches
    an item wins: a rule matches when the item's name holds at least one term of every group of `allOf`
    and no term of `noneOf`; a term matches at the start of a word, case and accents ignored,
    punctuation read as a space (`short` matches « Shorts », `north face` matches « North-Face »,
    `sport` does not match « transport »). A grid only ever writes the purchase price, only where it is
    empty, on every item of the stock (sold ones included, purchases excluded); nothing is sent to a
    marketplace. Prices are in the seller's currency (another one is `422 currency_mismatch`). At most
    100 rules, 50 groups per rule and 50 terms per group or exclusion list, 100 characters per term.
    Requires `items:write` and an `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (PurchasePriceApplicationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PurchasePriceApplication]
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
    body: PurchasePriceApplicationRequest,
    idempotency_key: str,
) -> ErrorResponse | PurchasePriceApplication | None:
    """Apply a purchase-price grid, on chosen items or the next batch

     Writes a grid's prices and reads the items back: either `itemIds` (1 to 50 chosen items, a test:
    each one with its price before and after, or why it was skipped) or the next batch of `batchSize`
    items (1 to 500, default 200, the items to set taken by id). `remaining` says how many are left:
    send the same grid again until it is 0. Since only empty prices are written, a run stopped halfway
    resumes exactly where it stopped and never writes an item twice. `errors` lists the items written
    but not read back with their rule's price. The rules are checked in order and the first that matches
    an item wins: a rule matches when the item's name holds at least one term of every group of `allOf`
    and no term of `noneOf`; a term matches at the start of a word, case and accents ignored,
    punctuation read as a space (`short` matches « Shorts », `north face` matches « North-Face »,
    `sport` does not match « transport »). A grid only ever writes the purchase price, only where it is
    empty, on every item of the stock (sold ones included, purchases excluded); nothing is sent to a
    marketplace. Prices are in the seller's currency (another one is `422 currency_mismatch`). At most
    100 rules, 50 groups per rule and 50 terms per group or exclusion list, 100 characters per term.
    Requires `items:write` and an `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (PurchasePriceApplicationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PurchasePriceApplication
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PurchasePriceApplicationRequest,
    idempotency_key: str,
) -> Response[ErrorResponse | PurchasePriceApplication]:
    """Apply a purchase-price grid, on chosen items or the next batch

     Writes a grid's prices and reads the items back: either `itemIds` (1 to 50 chosen items, a test:
    each one with its price before and after, or why it was skipped) or the next batch of `batchSize`
    items (1 to 500, default 200, the items to set taken by id). `remaining` says how many are left:
    send the same grid again until it is 0. Since only empty prices are written, a run stopped halfway
    resumes exactly where it stopped and never writes an item twice. `errors` lists the items written
    but not read back with their rule's price. The rules are checked in order and the first that matches
    an item wins: a rule matches when the item's name holds at least one term of every group of `allOf`
    and no term of `noneOf`; a term matches at the start of a word, case and accents ignored,
    punctuation read as a space (`short` matches « Shorts », `north face` matches « North-Face »,
    `sport` does not match « transport »). A grid only ever writes the purchase price, only where it is
    empty, on every item of the stock (sold ones included, purchases excluded); nothing is sent to a
    marketplace. Prices are in the seller's currency (another one is `422 currency_mismatch`). At most
    100 rules, 50 groups per rule and 50 terms per group or exclusion list, 100 characters per term.
    Requires `items:write` and an `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (PurchasePriceApplicationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PurchasePriceApplication]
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
    body: PurchasePriceApplicationRequest,
    idempotency_key: str,
) -> ErrorResponse | PurchasePriceApplication | None:
    """Apply a purchase-price grid, on chosen items or the next batch

     Writes a grid's prices and reads the items back: either `itemIds` (1 to 50 chosen items, a test:
    each one with its price before and after, or why it was skipped) or the next batch of `batchSize`
    items (1 to 500, default 200, the items to set taken by id). `remaining` says how many are left:
    send the same grid again until it is 0. Since only empty prices are written, a run stopped halfway
    resumes exactly where it stopped and never writes an item twice. `errors` lists the items written
    but not read back with their rule's price. The rules are checked in order and the first that matches
    an item wins: a rule matches when the item's name holds at least one term of every group of `allOf`
    and no term of `noneOf`; a term matches at the start of a word, case and accents ignored,
    punctuation read as a space (`short` matches « Shorts », `north face` matches « North-Face »,
    `sport` does not match « transport »). A grid only ever writes the purchase price, only where it is
    empty, on every item of the stock (sold ones included, purchases excluded); nothing is sent to a
    marketplace. Prices are in the seller's currency (another one is `422 currency_mismatch`). At most
    100 rules, 50 groups per rule and 50 terms per group or exclusion list, 100 characters per term.
    Requires `items:write` and an `Idempotency-Key`.

    Args:
        idempotency_key (str):
        body (PurchasePriceApplicationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PurchasePriceApplication
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
