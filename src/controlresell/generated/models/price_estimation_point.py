from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="PriceEstimationPoint")


@_attrs_define
class PriceEstimationPoint:
    """
    Attributes:
        price (Money):
        sale_probability_30_d (float):
        median_days (float | None | Unset):
    """

    price: Money
    sale_probability_30_d: float
    median_days: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price = self.price.to_dict()

        sale_probability_30_d = self.sale_probability_30_d

        median_days: float | None | Unset
        if isinstance(self.median_days, Unset):
            median_days = UNSET
        else:
            median_days = self.median_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "price": price,
                "saleProbability30d": sale_probability_30_d,
            }
        )
        if median_days is not UNSET:
            field_dict["medianDays"] = median_days

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        price = Money.from_dict(d.pop("price"))

        sale_probability_30_d = d.pop("saleProbability30d")

        def _parse_median_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_days = _parse_median_days(d.pop("medianDays", UNSET))

        price_estimation_point = cls(
            price=price,
            sale_probability_30_d=sale_probability_30_d,
            median_days=median_days,
        )

        price_estimation_point.additional_properties = d
        return price_estimation_point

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
