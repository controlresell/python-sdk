from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.purchase_price_simulation import PurchasePriceSimulation
from ...models.purchase_price_simulation_request import PurchasePriceSimulationRequest
from ...types import Response


def _get_kwargs(
    *,
    body: PurchasePriceSimulationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/items/purchase-prices/simulate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PurchasePriceSimulation:
    if response.status_code == 200:
        response_200 = PurchasePriceSimulation.from_dict(response.json())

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
) -> Response[ErrorResponse | PurchasePriceSimulation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PurchasePriceSimulationRequest,
) -> Response[ErrorResponse | PurchasePriceSimulation]:
    """Simulate a purchase-price grid on the seller's stock

     Reads the whole stock and says what a grid of rules would write, without writing anything: per rule
    the items it would set (sold / unsold, 3 examples) and the items it matches whose price is already
    set; the ambiguous items (matching several rules) and the unmatched ones with an empty price, listed
    by pages (`offset`, `limit` up to 100, `nextOffset`); the items already priced; the totals. The
    rules are checked in order and the first that matches an item wins: a rule matches when the item's
    name holds at least one term of every group of `allOf` and no term of `noneOf`; a term matches at
    the start of a word, case and accents ignored, punctuation read as a space (`short` matches « Shorts
    », `north face` matches « North-Face », `sport` does not match « transport »). A grid only ever
    writes the purchase price, only where it is empty, on every item of the stock (sold ones included,
    purchases excluded); nothing is sent to a marketplace. Prices are in the seller's currency (another
    one is `422 currency_mismatch`). At most 100 rules, 50 groups per rule and 50 terms per group or
    exclusion list, 100 characters per term. Requires `items:read`; no `Idempotency-Key`.

    Args:
        body (PurchasePriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PurchasePriceSimulation]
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
    body: PurchasePriceSimulationRequest,
) -> ErrorResponse | PurchasePriceSimulation | None:
    """Simulate a purchase-price grid on the seller's stock

     Reads the whole stock and says what a grid of rules would write, without writing anything: per rule
    the items it would set (sold / unsold, 3 examples) and the items it matches whose price is already
    set; the ambiguous items (matching several rules) and the unmatched ones with an empty price, listed
    by pages (`offset`, `limit` up to 100, `nextOffset`); the items already priced; the totals. The
    rules are checked in order and the first that matches an item wins: a rule matches when the item's
    name holds at least one term of every group of `allOf` and no term of `noneOf`; a term matches at
    the start of a word, case and accents ignored, punctuation read as a space (`short` matches « Shorts
    », `north face` matches « North-Face », `sport` does not match « transport »). A grid only ever
    writes the purchase price, only where it is empty, on every item of the stock (sold ones included,
    purchases excluded); nothing is sent to a marketplace. Prices are in the seller's currency (another
    one is `422 currency_mismatch`). At most 100 rules, 50 groups per rule and 50 terms per group or
    exclusion list, 100 characters per term. Requires `items:read`; no `Idempotency-Key`.

    Args:
        body (PurchasePriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PurchasePriceSimulation
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PurchasePriceSimulationRequest,
) -> Response[ErrorResponse | PurchasePriceSimulation]:
    """Simulate a purchase-price grid on the seller's stock

     Reads the whole stock and says what a grid of rules would write, without writing anything: per rule
    the items it would set (sold / unsold, 3 examples) and the items it matches whose price is already
    set; the ambiguous items (matching several rules) and the unmatched ones with an empty price, listed
    by pages (`offset`, `limit` up to 100, `nextOffset`); the items already priced; the totals. The
    rules are checked in order and the first that matches an item wins: a rule matches when the item's
    name holds at least one term of every group of `allOf` and no term of `noneOf`; a term matches at
    the start of a word, case and accents ignored, punctuation read as a space (`short` matches « Shorts
    », `north face` matches « North-Face », `sport` does not match « transport »). A grid only ever
    writes the purchase price, only where it is empty, on every item of the stock (sold ones included,
    purchases excluded); nothing is sent to a marketplace. Prices are in the seller's currency (another
    one is `422 currency_mismatch`). At most 100 rules, 50 groups per rule and 50 terms per group or
    exclusion list, 100 characters per term. Requires `items:read`; no `Idempotency-Key`.

    Args:
        body (PurchasePriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PurchasePriceSimulation]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PurchasePriceSimulationRequest,
) -> ErrorResponse | PurchasePriceSimulation | None:
    """Simulate a purchase-price grid on the seller's stock

     Reads the whole stock and says what a grid of rules would write, without writing anything: per rule
    the items it would set (sold / unsold, 3 examples) and the items it matches whose price is already
    set; the ambiguous items (matching several rules) and the unmatched ones with an empty price, listed
    by pages (`offset`, `limit` up to 100, `nextOffset`); the items already priced; the totals. The
    rules are checked in order and the first that matches an item wins: a rule matches when the item's
    name holds at least one term of every group of `allOf` and no term of `noneOf`; a term matches at
    the start of a word, case and accents ignored, punctuation read as a space (`short` matches « Shorts
    », `north face` matches « North-Face », `sport` does not match « transport »). A grid only ever
    writes the purchase price, only where it is empty, on every item of the stock (sold ones included,
    purchases excluded); nothing is sent to a marketplace. Prices are in the seller's currency (another
    one is `422 currency_mismatch`). At most 100 rules, 50 groups per rule and 50 terms per group or
    exclusion list, 100 characters per term. Requires `items:read`; no `Idempotency-Key`.

    Args:
        body (PurchasePriceSimulationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PurchasePriceSimulation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
