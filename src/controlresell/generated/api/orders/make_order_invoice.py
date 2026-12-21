from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.order_invoice import OrderInvoice
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/public/v1/orders/{id}/invoice".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | OrderInvoice:
    if response.status_code == 200:
        response_200 = OrderInvoice.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    response_default = ErrorResponse.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | OrderInvoice]:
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
    idempotency_key: str,
) -> Response[ErrorResponse | OrderInvoice]:
    """Make the invoice of an order, or make it again

     Makes the invoice of one of the seller's orders, like the « Générer la facture » button of the order
    in the app: an order without one gets it; an existing one is made anew with the same number, from
    the order and the seller's business profile as they are today (today's date, draft status, amounts
    and VAT recomputed; the old PDF is replaced), which cannot be taken back. It needs the seller's
    active business profile, set in the app: without it, a `422 no_active_business_profile`, nothing
    changed. A `422 invoice_generation_failed` says the new invoice could not be made after the previous
    one was deleted: the order may have no invoice now; retry once with a new `Idempotency-Key`. The
    answer gives the invoice's number, status, total and a signed link to its PDF that expires: download
    the PDF at once, no route reads the invoice again. Requires `orders:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | OrderInvoice]
    """

    kwargs = _get_kwargs(
        id=id,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> ErrorResponse | OrderInvoice | None:
    """Make the invoice of an order, or make it again

     Makes the invoice of one of the seller's orders, like the « Générer la facture » button of the order
    in the app: an order without one gets it; an existing one is made anew with the same number, from
    the order and the seller's business profile as they are today (today's date, draft status, amounts
    and VAT recomputed; the old PDF is replaced), which cannot be taken back. It needs the seller's
    active business profile, set in the app: without it, a `422 no_active_business_profile`, nothing
    changed. A `422 invoice_generation_failed` says the new invoice could not be made after the previous
    one was deleted: the order may have no invoice now; retry once with a new `Idempotency-Key`. The
    answer gives the invoice's number, status, total and a signed link to its PDF that expires: download
    the PDF at once, no route reads the invoice again. Requires `orders:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | OrderInvoice
    """

    return sync_detailed(
        id=id,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[ErrorResponse | OrderInvoice]:
    """Make the invoice of an order, or make it again

     Makes the invoice of one of the seller's orders, like the « Générer la facture » button of the order
    in the app: an order without one gets it; an existing one is made anew with the same number, from
    the order and the seller's business profile as they are today (today's date, draft status, amounts
    and VAT recomputed; the old PDF is replaced), which cannot be taken back. It needs the seller's
    active business profile, set in the app: without it, a `422 no_active_business_profile`, nothing
    changed. A `422 invoice_generation_failed` says the new invoice could not be made after the previous
    one was deleted: the order may have no invoice now; retry once with a new `Idempotency-Key`. The
    answer gives the invoice's number, status, total and a signed link to its PDF that expires: download
    the PDF at once, no route reads the invoice again. Requires `orders:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | OrderInvoice]
    """

    kwargs = _get_kwargs(
        id=id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> ErrorResponse | OrderInvoice | None:
    """Make the invoice of an order, or make it again

     Makes the invoice of one of the seller's orders, like the « Générer la facture » button of the order
    in the app: an order without one gets it; an existing one is made anew with the same number, from
    the order and the seller's business profile as they are today (today's date, draft status, amounts
    and VAT recomputed; the old PDF is replaced), which cannot be taken back. It needs the seller's
    active business profile, set in the app: without it, a `422 no_active_business_profile`, nothing
    changed. A `422 invoice_generation_failed` says the new invoice could not be made after the previous
    one was deleted: the order may have no invoice now; retry once with a new `Idempotency-Key`. The
    answer gives the invoice's number, status, total and a signed link to its PDF that expires: download
    the PDF at once, no route reads the invoice again. Requires `orders:write` and an `Idempotency-Key`.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | OrderInvoice
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            idempotency_key=idempotency_key,
        )
    ).parsed
