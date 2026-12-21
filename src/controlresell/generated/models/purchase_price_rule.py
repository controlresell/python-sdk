from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="PurchasePriceRule")


@_attrs_define
class PurchasePriceRule:
    """
    Attributes:
        all_of (list[list[str]]):
        price (Money):
        none_of (list[str] | Unset):
        name (None | str | Unset):
    """

    all_of: list[list[str]]
    price: Money
    none_of: list[str] | Unset = UNSET
    name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        all_of = []
        for all_of_item_data in self.all_of:
            all_of_item = all_of_item_data

            all_of.append(all_of_item)

        price = self.price.to_dict()

        none_of: list[str] | Unset = UNSET
        if not isinstance(self.none_of, Unset):
            none_of = self.none_of

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allOf": all_of,
                "price": price,
            }
        )
        if none_of is not UNSET:
            field_dict["noneOf"] = none_of
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        all_of = []
        _all_of = d.pop("allOf")
        for all_of_item_data in _all_of:
            all_of_item = cast(list[str], all_of_item_data)

            all_of.append(all_of_item)

        price = Money.from_dict(d.pop("price"))

        none_of = cast(list[str], d.pop("noneOf", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        purchase_price_rule = cls(
            all_of=all_of,
            price=price,
            none_of=none_of,
            name=name,
        )

        purchase_price_rule.additional_properties = d
        return purchase_price_rule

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
