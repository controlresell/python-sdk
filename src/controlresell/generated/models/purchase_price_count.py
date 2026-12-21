from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PurchasePriceCount")


@_attrs_define
class PurchasePriceCount:
    """
    Attributes:
        sold (int):
        unsold (int):
        total (int):
    """

    sold: int
    unsold: int
    total: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sold = self.sold

        unsold = self.unsold

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sold": sold,
                "unsold": unsold,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sold = d.pop("sold")

        unsold = d.pop("unsold")

        total = d.pop("total")

        purchase_price_count = cls(
            sold=sold,
            unsold=unsold,
            total=total,
        )

        purchase_price_count.additional_properties = d
        return purchase_price_count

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
