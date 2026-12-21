from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="SubscriptionLimit")


@_attrs_define
class SubscriptionLimit:
    """
    Attributes:
        name (str):
        used (int):
        included (int | None | Unset):
        period (None | str | Unset):
        extra_unit_price (Money | None | Unset):
    """

    name: str
    used: int
    included: int | None | Unset = UNSET
    period: None | str | Unset = UNSET
    extra_unit_price: Money | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        name = self.name

        used = self.used

        included: int | None | Unset
        if isinstance(self.included, Unset):
            included = UNSET
        else:
            included = self.included

        period: None | str | Unset
        if isinstance(self.period, Unset):
            period = UNSET
        else:
            period = self.period

        extra_unit_price: dict[str, Any] | None | Unset
        if isinstance(self.extra_unit_price, Unset):
            extra_unit_price = UNSET
        elif isinstance(self.extra_unit_price, Money):
            extra_unit_price = self.extra_unit_price.to_dict()
        else:
            extra_unit_price = self.extra_unit_price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "used": used,
            }
        )
        if included is not UNSET:
            field_dict["included"] = included
        if period is not UNSET:
            field_dict["period"] = period
        if extra_unit_price is not UNSET:
            field_dict["extraUnitPrice"] = extra_unit_price

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        name = d.pop("name")

        used = d.pop("used")

        def _parse_included(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        included = _parse_included(d.pop("included", UNSET))

        def _parse_period(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        period = _parse_period(d.pop("period", UNSET))

        def _parse_extra_unit_price(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extra_unit_price_type_0 = Money.from_dict(data)

                return extra_unit_price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        extra_unit_price = _parse_extra_unit_price(d.pop("extraUnitPrice", UNSET))

        subscription_limit = cls(
            name=name,
            used=used,
            included=included,
            period=period,
            extra_unit_price=extra_unit_price,
        )

        subscription_limit.additional_properties = d
        return subscription_limit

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
