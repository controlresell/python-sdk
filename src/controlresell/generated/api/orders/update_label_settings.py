from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.label_settings import LabelSettings
from ...models.label_settings_update_request import LabelSettingsUpdateRequest
from ...types import Response


def _get_kwargs(
    *,
    body: LabelSettingsUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/public/v1/orders/label-settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | LabelSettings:
    if response.status_code == 200:
        response_200 = LabelSettings.from_dict(response.json())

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
) -> Response[ErrorResponse | LabelSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: LabelSettingsUpdateRequest,
) -> Response[ErrorResponse | LabelSettings]:
    """Replace the seller's shipping label settings

     Replaces the seller's shipping label settings, as the app saves them and the MCP tool
    `set_labels_preference` does: send the whole settings, as `GET` answers them.
    `disableAutomaticLabelCreation` is `true` when ControlResell does not create a new sale's label by
    itself. `dropOffType` is where the parcel is dropped off. `titleType` is what the banner on top of
    the label shows: the item's name, its SKU, both, or `NONE` for no banner. `dropOffType` is one of
    MAILBOX, PICKUP_POINT, `titleType` one of ITEM_NAME, SKU, BOTH, NONE; another value is refused (`400
    bad_request`), nothing written. Requires `items:write`.

    Args:
        body (LabelSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | LabelSettings]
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
    body: LabelSettingsUpdateRequest,
) -> ErrorResponse | LabelSettings | None:
    """Replace the seller's shipping label settings

     Replaces the seller's shipping label settings, as the app saves them and the MCP tool
    `set_labels_preference` does: send the whole settings, as `GET` answers them.
    `disableAutomaticLabelCreation` is `true` when ControlResell does not create a new sale's label by
    itself. `dropOffType` is where the parcel is dropped off. `titleType` is what the banner on top of
    the label shows: the item's name, its SKU, both, or `NONE` for no banner. `dropOffType` is one of
    MAILBOX, PICKUP_POINT, `titleType` one of ITEM_NAME, SKU, BOTH, NONE; another value is refused (`400
    bad_request`), nothing written. Requires `items:write`.

    Args:
        body (LabelSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | LabelSettings
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: LabelSettingsUpdateRequest,
) -> Response[ErrorResponse | LabelSettings]:
    """Replace the seller's shipping label settings

     Replaces the seller's shipping label settings, as the app saves them and the MCP tool
    `set_labels_preference` does: send the whole settings, as `GET` answers them.
    `disableAutomaticLabelCreation` is `true` when ControlResell does not create a new sale's label by
    itself. `dropOffType` is where the parcel is dropped off. `titleType` is what the banner on top of
    the label shows: the item's name, its SKU, both, or `NONE` for no banner. `dropOffType` is one of
    MAILBOX, PICKUP_POINT, `titleType` one of ITEM_NAME, SKU, BOTH, NONE; another value is refused (`400
    bad_request`), nothing written. Requires `items:write`.

    Args:
        body (LabelSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | LabelSettings]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: LabelSettingsUpdateRequest,
) -> ErrorResponse | LabelSettings | None:
    """Replace the seller's shipping label settings

     Replaces the seller's shipping label settings, as the app saves them and the MCP tool
    `set_labels_preference` does: send the whole settings, as `GET` answers them.
    `disableAutomaticLabelCreation` is `true` when ControlResell does not create a new sale's label by
    itself. `dropOffType` is where the parcel is dropped off. `titleType` is what the banner on top of
    the label shows: the item's name, its SKU, both, or `NONE` for no banner. `dropOffType` is one of
    MAILBOX, PICKUP_POINT, `titleType` one of ITEM_NAME, SKU, BOTH, NONE; another value is refused (`400
    bad_request`), nothing written. Requires `items:write`.

    Args:
        body (LabelSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | LabelSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
