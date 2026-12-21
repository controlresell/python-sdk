from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.closet_promotion import ClosetPromotion
from ...models.closet_promotion_auto_request import ClosetPromotionAutoRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ClosetPromotionAutoRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/public/v1/accounts/{id}/closet-promotion/auto".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ClosetPromotion | ErrorResponse:
    if response.status_code == 200:
        response_200 = ClosetPromotion.from_dict(response.json())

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
) -> Response[ClosetPromotion | ErrorResponse]:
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
    body: ClosetPromotionAutoRequest,
) -> Response[ClosetPromotion | ErrorResponse]:
    """Switch the automatic Vitrine of a Vinted account on or off

     Switches the automatic Vitrine of one of the seller's Vinted accounts on (`enabled: true`) or off
    (`enabled: false`), like the switch of « Vitrine automatique » in the app. On, ControlResell buys a
    new Vitrine at the end of each one, between 8 h and 21 h (Paris), charged to the seller by Vinted at
    its price of the day: switching it on with no Vitrine running can buy one within the hour. On needs
    a Business plan or above (`closet_promotion_auto_requires_business`, nothing written) and clears a
    suspension after a payment failure, even when it is already on, so the purchases start again; off is
    always allowed and clears it too. Outside a suspension, sending the same value again changes
    nothing. The Vitrine (closet promotion) puts up to 15 listings of a Vinted account at the top of
    Vinted's catalogue for 7 days, for a price Vinted sets for each seller and charges to the seller.
    The state is the one last read from Vinted (`readAt`): `active` is `null` when it is unknown, never
    « not in the Vitrine ». An account that is not Vinted is refused (`closet_promotion_refused`,
    `params.reason` = `NOT_SUPPORTED`). Requires `closet_promotion:write`.

    Args:
        id (UUID):
        body (ClosetPromotionAutoRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClosetPromotion | ErrorResponse]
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
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ClosetPromotionAutoRequest,
) -> ClosetPromotion | ErrorResponse | None:
    """Switch the automatic Vitrine of a Vinted account on or off

     Switches the automatic Vitrine of one of the seller's Vinted accounts on (`enabled: true`) or off
    (`enabled: false`), like the switch of « Vitrine automatique » in the app. On, ControlResell buys a
    new Vitrine at the end of each one, between 8 h and 21 h (Paris), charged to the seller by Vinted at
    its price of the day: switching it on with no Vitrine running can buy one within the hour. On needs
    a Business plan or above (`closet_promotion_auto_requires_business`, nothing written) and clears a
    suspension after a payment failure, even when it is already on, so the purchases start again; off is
    always allowed and clears it too. Outside a suspension, sending the same value again changes
    nothing. The Vitrine (closet promotion) puts up to 15 listings of a Vinted account at the top of
    Vinted's catalogue for 7 days, for a price Vinted sets for each seller and charges to the seller.
    The state is the one last read from Vinted (`readAt`): `active` is `null` when it is unknown, never
    « not in the Vitrine ». An account that is not Vinted is refused (`closet_promotion_refused`,
    `params.reason` = `NOT_SUPPORTED`). Requires `closet_promotion:write`.

    Args:
        id (UUID):
        body (ClosetPromotionAutoRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClosetPromotion | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ClosetPromotionAutoRequest,
) -> Response[ClosetPromotion | ErrorResponse]:
    """Switch the automatic Vitrine of a Vinted account on or off

     Switches the automatic Vitrine of one of the seller's Vinted accounts on (`enabled: true`) or off
    (`enabled: false`), like the switch of « Vitrine automatique » in the app. On, ControlResell buys a
    new Vitrine at the end of each one, between 8 h and 21 h (Paris), charged to the seller by Vinted at
    its price of the day: switching it on with no Vitrine running can buy one within the hour. On needs
    a Business plan or above (`closet_promotion_auto_requires_business`, nothing written) and clears a
    suspension after a payment failure, even when it is already on, so the purchases start again; off is
    always allowed and clears it too. Outside a suspension, sending the same value again changes
    nothing. The Vitrine (closet promotion) puts up to 15 listings of a Vinted account at the top of
    Vinted's catalogue for 7 days, for a price Vinted sets for each seller and charges to the seller.
    The state is the one last read from Vinted (`readAt`): `active` is `null` when it is unknown, never
    « not in the Vitrine ». An account that is not Vinted is refused (`closet_promotion_refused`,
    `params.reason` = `NOT_SUPPORTED`). Requires `closet_promotion:write`.

    Args:
        id (UUID):
        body (ClosetPromotionAutoRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClosetPromotion | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ClosetPromotionAutoRequest,
) -> ClosetPromotion | ErrorResponse | None:
    """Switch the automatic Vitrine of a Vinted account on or off

     Switches the automatic Vitrine of one of the seller's Vinted accounts on (`enabled: true`) or off
    (`enabled: false`), like the switch of « Vitrine automatique » in the app. On, ControlResell buys a
    new Vitrine at the end of each one, between 8 h and 21 h (Paris), charged to the seller by Vinted at
    its price of the day: switching it on with no Vitrine running can buy one within the hour. On needs
    a Business plan or above (`closet_promotion_auto_requires_business`, nothing written) and clears a
    suspension after a payment failure, even when it is already on, so the purchases start again; off is
    always allowed and clears it too. Outside a suspension, sending the same value again changes
    nothing. The Vitrine (closet promotion) puts up to 15 listings of a Vinted account at the top of
    Vinted's catalogue for 7 days, for a price Vinted sets for each seller and charges to the seller.
    The state is the one last read from Vinted (`readAt`): `active` is `null` when it is unknown, never
    « not in the Vitrine ». An account that is not Vinted is refused (`closet_promotion_refused`,
    `params.reason` = `NOT_SUPPORTED`). Requires `closet_promotion:write`.

    Args:
        id (UUID):
        body (ClosetPromotionAutoRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClosetPromotion | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
