from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.closet_promotion_run import ClosetPromotionRun


T = TypeVar("T", bound="ClosetPromotion")


@_attrs_define
class ClosetPromotion:
    """
    Attributes:
        account_id (UUID):
        auto (bool):
        auto_allowed (bool):
        pending (bool):
        can_buy (bool):
        history (list[ClosetPromotionRun]):
        active (bool | None | Unset):
        ends_at (datetime.datetime | None | Unset):
        read_at (datetime.datetime | None | Unset):
        auto_suspended_at (datetime.datetime | None | Unset):
    """

    account_id: UUID
    auto: bool
    auto_allowed: bool
    pending: bool
    can_buy: bool
    history: list[ClosetPromotionRun]
    active: bool | None | Unset = UNSET
    ends_at: datetime.datetime | None | Unset = UNSET
    read_at: datetime.datetime | None | Unset = UNSET
    auto_suspended_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = str(self.account_id)

        auto = self.auto

        auto_allowed = self.auto_allowed

        pending = self.pending

        can_buy = self.can_buy

        history = []
        for history_item_data in self.history:
            history_item = history_item_data.to_dict()
            history.append(history_item)

        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        ends_at: None | str | Unset
        if isinstance(self.ends_at, Unset):
            ends_at = UNSET
        elif isinstance(self.ends_at, datetime.datetime):
            ends_at = self.ends_at.isoformat()
        else:
            ends_at = self.ends_at

        read_at: None | str | Unset
        if isinstance(self.read_at, Unset):
            read_at = UNSET
        elif isinstance(self.read_at, datetime.datetime):
            read_at = self.read_at.isoformat()
        else:
            read_at = self.read_at

        auto_suspended_at: None | str | Unset
        if isinstance(self.auto_suspended_at, Unset):
            auto_suspended_at = UNSET
        elif isinstance(self.auto_suspended_at, datetime.datetime):
            auto_suspended_at = self.auto_suspended_at.isoformat()
        else:
            auto_suspended_at = self.auto_suspended_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accountId": account_id,
                "auto": auto,
                "autoAllowed": auto_allowed,
                "pending": pending,
                "canBuy": can_buy,
                "history": history,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if ends_at is not UNSET:
            field_dict["endsAt"] = ends_at
        if read_at is not UNSET:
            field_dict["readAt"] = read_at
        if auto_suspended_at is not UNSET:
            field_dict["autoSuspendedAt"] = auto_suspended_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.closet_promotion_run import ClosetPromotionRun

        d = dict(src_dict)
        account_id = UUID(d.pop("accountId"))

        auto = d.pop("auto")

        auto_allowed = d.pop("autoAllowed")

        pending = d.pop("pending")

        can_buy = d.pop("canBuy")

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = ClosetPromotionRun.from_dict(history_item_data)

            history.append(history_item)

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_ends_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_at_type_0 = datetime.datetime.fromisoformat(data)

                return ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ends_at = _parse_ends_at(d.pop("endsAt", UNSET))

        def _parse_read_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                read_at_type_0 = datetime.datetime.fromisoformat(data)

                return read_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        read_at = _parse_read_at(d.pop("readAt", UNSET))

        def _parse_auto_suspended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auto_suspended_at_type_0 = datetime.datetime.fromisoformat(data)

                return auto_suspended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        auto_suspended_at = _parse_auto_suspended_at(d.pop("autoSuspendedAt", UNSET))

        closet_promotion = cls(
            account_id=account_id,
            auto=auto,
            auto_allowed=auto_allowed,
            pending=pending,
            can_buy=can_buy,
            history=history,
            active=active,
            ends_at=ends_at,
            read_at=read_at,
            auto_suspended_at=auto_suspended_at,
        )

        closet_promotion.additional_properties = d
        return closet_promotion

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
