from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.notification_settings import NotificationSettings
from ...models.notification_settings_update_request import (
    NotificationSettingsUpdateRequest,
)
from ...types import Response


def _get_kwargs(
    *,
    body: NotificationSettingsUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/public/v1/notifications/settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | NotificationSettings:
    if response.status_code == 200:
        response_200 = NotificationSettings.from_dict(response.json())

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
) -> Response[ErrorResponse | NotificationSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NotificationSettingsUpdateRequest,
) -> Response[ErrorResponse | NotificationSettings]:
    """Change the seller's notification settings

     Changes the seller's notification settings, as Settings › Notifications saves them in the app, with
    a JSON merge patch: a field left out keeps its value, and so does a type left out of `switches`;
    `accountIds: null` goes back to every account. `switches` lists every notification type by name
    (`SOLD_ITEM`, `NEW_MESSAGE`, `DAILY_RECAP`…), `true` when it is on; a type the seller never switched
    is on. `dailyRecapHour` is the hour, in Paris, of the recap of the day: `20`, `21`, `22`, `23`, or
    `0` for midnight (the default). `accountIds` is `null` for every account (one added later included),
    or the accounts whose notifications the seller receives (empty: none, the recaps included); a
    notification of no account is sent whatever it says. The save is queued and written within seconds:
    the answer is the settings as they read once it is. An hour that is not one of the choices is
    refused (`notification_preferences_recap_hour_invalid`), an account that is not the seller's too
    (404 `notification_preferences_account_not_found`); nothing is written. Requires `items:write`.

    Args:
        body (NotificationSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | NotificationSettings]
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
    body: NotificationSettingsUpdateRequest,
) -> ErrorResponse | NotificationSettings | None:
    """Change the seller's notification settings

     Changes the seller's notification settings, as Settings › Notifications saves them in the app, with
    a JSON merge patch: a field left out keeps its value, and so does a type left out of `switches`;
    `accountIds: null` goes back to every account. `switches` lists every notification type by name
    (`SOLD_ITEM`, `NEW_MESSAGE`, `DAILY_RECAP`…), `true` when it is on; a type the seller never switched
    is on. `dailyRecapHour` is the hour, in Paris, of the recap of the day: `20`, `21`, `22`, `23`, or
    `0` for midnight (the default). `accountIds` is `null` for every account (one added later included),
    or the accounts whose notifications the seller receives (empty: none, the recaps included); a
    notification of no account is sent whatever it says. The save is queued and written within seconds:
    the answer is the settings as they read once it is. An hour that is not one of the choices is
    refused (`notification_preferences_recap_hour_invalid`), an account that is not the seller's too
    (404 `notification_preferences_account_not_found`); nothing is written. Requires `items:write`.

    Args:
        body (NotificationSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | NotificationSettings
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NotificationSettingsUpdateRequest,
) -> Response[ErrorResponse | NotificationSettings]:
    """Change the seller's notification settings

     Changes the seller's notification settings, as Settings › Notifications saves them in the app, with
    a JSON merge patch: a field left out keeps its value, and so does a type left out of `switches`;
    `accountIds: null` goes back to every account. `switches` lists every notification type by name
    (`SOLD_ITEM`, `NEW_MESSAGE`, `DAILY_RECAP`…), `true` when it is on; a type the seller never switched
    is on. `dailyRecapHour` is the hour, in Paris, of the recap of the day: `20`, `21`, `22`, `23`, or
    `0` for midnight (the default). `accountIds` is `null` for every account (one added later included),
    or the accounts whose notifications the seller receives (empty: none, the recaps included); a
    notification of no account is sent whatever it says. The save is queued and written within seconds:
    the answer is the settings as they read once it is. An hour that is not one of the choices is
    refused (`notification_preferences_recap_hour_invalid`), an account that is not the seller's too
    (404 `notification_preferences_account_not_found`); nothing is written. Requires `items:write`.

    Args:
        body (NotificationSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | NotificationSettings]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NotificationSettingsUpdateRequest,
) -> ErrorResponse | NotificationSettings | None:
    """Change the seller's notification settings

     Changes the seller's notification settings, as Settings › Notifications saves them in the app, with
    a JSON merge patch: a field left out keeps its value, and so does a type left out of `switches`;
    `accountIds: null` goes back to every account. `switches` lists every notification type by name
    (`SOLD_ITEM`, `NEW_MESSAGE`, `DAILY_RECAP`…), `true` when it is on; a type the seller never switched
    is on. `dailyRecapHour` is the hour, in Paris, of the recap of the day: `20`, `21`, `22`, `23`, or
    `0` for midnight (the default). `accountIds` is `null` for every account (one added later included),
    or the accounts whose notifications the seller receives (empty: none, the recaps included); a
    notification of no account is sent whatever it says. The save is queued and written within seconds:
    the answer is the settings as they read once it is. An hour that is not one of the choices is
    refused (`notification_preferences_recap_hour_invalid`), an account that is not the seller's too
    (404 `notification_preferences_account_not_found`); nothing is written. Requires `items:write`.

    Args:
        body (NotificationSettingsUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | NotificationSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
