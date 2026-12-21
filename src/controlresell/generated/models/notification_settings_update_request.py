from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_settings_update_request_switches_type_0 import (
        NotificationSettingsUpdateRequestSwitchesType0,
    )


T = TypeVar("T", bound="NotificationSettingsUpdateRequest")


@_attrs_define
class NotificationSettingsUpdateRequest:
    """
    Attributes:
        switches (None | NotificationSettingsUpdateRequestSwitchesType0 | Unset):
        daily_recap_hour (int | None | Unset):
        account_ids (list[UUID] | None | Unset):
    """

    switches: None | NotificationSettingsUpdateRequestSwitchesType0 | Unset = UNSET
    daily_recap_hour: int | None | Unset = UNSET
    account_ids: list[UUID] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_settings_update_request_switches_type_0 import (
            NotificationSettingsUpdateRequestSwitchesType0,
        )

        switches: dict[str, Any] | None | Unset
        if isinstance(self.switches, Unset):
            switches = UNSET
        elif isinstance(self.switches, NotificationSettingsUpdateRequestSwitchesType0):
            switches = self.switches.to_dict()
        else:
            switches = self.switches

        daily_recap_hour: int | None | Unset
        if isinstance(self.daily_recap_hour, Unset):
            daily_recap_hour = UNSET
        else:
            daily_recap_hour = self.daily_recap_hour

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = []
            for account_ids_type_0_item_data in self.account_ids:
                account_ids_type_0_item = str(account_ids_type_0_item_data)
                account_ids.append(account_ids_type_0_item)

        else:
            account_ids = self.account_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if switches is not UNSET:
            field_dict["switches"] = switches
        if daily_recap_hour is not UNSET:
            field_dict["dailyRecapHour"] = daily_recap_hour
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.notification_settings_update_request_switches_type_0 import (
            NotificationSettingsUpdateRequestSwitchesType0,
        )

        d = dict(src_dict)

        def _parse_switches(
            data: object,
        ) -> None | NotificationSettingsUpdateRequestSwitchesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                switches_type_0 = (
                    NotificationSettingsUpdateRequestSwitchesType0.from_dict(data)
                )

                return switches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | NotificationSettingsUpdateRequestSwitchesType0 | Unset, data
            )

        switches = _parse_switches(d.pop("switches", UNSET))

        def _parse_daily_recap_hour(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        daily_recap_hour = _parse_daily_recap_hour(d.pop("dailyRecapHour", UNSET))

        def _parse_account_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = []
                _account_ids_type_0 = data
                for account_ids_type_0_item_data in _account_ids_type_0:
                    account_ids_type_0_item = UUID(account_ids_type_0_item_data)

                    account_ids_type_0.append(account_ids_type_0_item)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("accountIds", UNSET))

        notification_settings_update_request = cls(
            switches=switches,
            daily_recap_hour=daily_recap_hour,
            account_ids=account_ids,
        )

        notification_settings_update_request.additional_properties = d
        return notification_settings_update_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
