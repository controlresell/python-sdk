from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ClosetPromotionRun")


@_attrs_define
class ClosetPromotionRun:
    """
    Attributes:
        source (str):
        status (str):
        requested_at (datetime.datetime):
        started_at (datetime.datetime | None | Unset):
        ends_at (datetime.datetime | None | Unset):
        normal_price (Money | None | Unset):
        paid_price (Money | None | Unset):
        discount_percent (int | None | Unset):
        failure_reason (None | str | Unset):
    """

    source: str
    status: str
    requested_at: datetime.datetime
    started_at: datetime.datetime | None | Unset = UNSET
    ends_at: datetime.datetime | None | Unset = UNSET
    normal_price: Money | None | Unset = UNSET
    paid_price: Money | None | Unset = UNSET
    discount_percent: int | None | Unset = UNSET
    failure_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        source = self.source

        status = self.status

        requested_at = self.requested_at.isoformat()

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        ends_at: None | str | Unset
        if isinstance(self.ends_at, Unset):
            ends_at = UNSET
        elif isinstance(self.ends_at, datetime.datetime):
            ends_at = self.ends_at.isoformat()
        else:
            ends_at = self.ends_at

        normal_price: dict[str, Any] | None | Unset
        if isinstance(self.normal_price, Unset):
            normal_price = UNSET
        elif isinstance(self.normal_price, Money):
            normal_price = self.normal_price.to_dict()
        else:
            normal_price = self.normal_price

        paid_price: dict[str, Any] | None | Unset
        if isinstance(self.paid_price, Unset):
            paid_price = UNSET
        elif isinstance(self.paid_price, Money):
            paid_price = self.paid_price.to_dict()
        else:
            paid_price = self.paid_price

        discount_percent: int | None | Unset
        if isinstance(self.discount_percent, Unset):
            discount_percent = UNSET
        else:
            discount_percent = self.discount_percent

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = self.failure_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "status": status,
                "requestedAt": requested_at,
            }
        )
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if ends_at is not UNSET:
            field_dict["endsAt"] = ends_at
        if normal_price is not UNSET:
            field_dict["normalPrice"] = normal_price
        if paid_price is not UNSET:
            field_dict["paidPrice"] = paid_price
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        source = d.pop("source")

        status = d.pop("status")

        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))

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

        def _parse_normal_price(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                normal_price_type_0 = Money.from_dict(data)

                return normal_price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        normal_price = _parse_normal_price(d.pop("normalPrice", UNSET))

        def _parse_paid_price(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                paid_price_type_0 = Money.from_dict(data)

                return paid_price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        paid_price = _parse_paid_price(d.pop("paidPrice", UNSET))

        def _parse_discount_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        discount_percent = _parse_discount_percent(d.pop("discountPercent", UNSET))

        def _parse_failure_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason", UNSET))

        closet_promotion_run = cls(
            source=source,
            status=status,
            requested_at=requested_at,
            started_at=started_at,
            ends_at=ends_at,
            normal_price=normal_price,
            paid_price=paid_price,
            discount_percent=discount_percent,
            failure_reason=failure_reason,
        )

        closet_promotion_run.additional_properties = d
        return closet_promotion_run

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
