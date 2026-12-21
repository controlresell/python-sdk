from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money
    from ..models.purchase_price_count import PurchasePriceCount
    from ..models.purchase_price_item import PurchasePriceItem


T = TypeVar("T", bound="PurchasePriceRuleOutcome")


@_attrs_define
class PurchasePriceRuleOutcome:
    """
    Attributes:
        rule (int):
        price (Money):
        to_write (PurchasePriceCount):
        already_set (int):
        examples (list[PurchasePriceItem]):
        name (None | str | Unset):
    """

    rule: int
    price: Money
    to_write: PurchasePriceCount
    already_set: int
    examples: list[PurchasePriceItem]
    name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rule = self.rule

        price = self.price.to_dict()

        to_write = self.to_write.to_dict()

        already_set = self.already_set

        examples = []
        for examples_item_data in self.examples:
            examples_item = examples_item_data.to_dict()
            examples.append(examples_item)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rule": rule,
                "price": price,
                "toWrite": to_write,
                "alreadySet": already_set,
                "examples": examples,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money
        from ..models.purchase_price_count import PurchasePriceCount
        from ..models.purchase_price_item import PurchasePriceItem

        d = dict(src_dict)
        rule = d.pop("rule")

        price = Money.from_dict(d.pop("price"))

        to_write = PurchasePriceCount.from_dict(d.pop("toWrite"))

        already_set = d.pop("alreadySet")

        examples = []
        _examples = d.pop("examples")
        for examples_item_data in _examples:
            examples_item = PurchasePriceItem.from_dict(examples_item_data)

            examples.append(examples_item)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        purchase_price_rule_outcome = cls(
            rule=rule,
            price=price,
            to_write=to_write,
            already_set=already_set,
            examples=examples,
            name=name,
        )

        purchase_price_rule_outcome.additional_properties = d
        return purchase_price_rule_outcome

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
