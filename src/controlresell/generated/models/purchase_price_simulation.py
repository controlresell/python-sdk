from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.purchase_price_count import PurchasePriceCount
    from ..models.purchase_price_item import PurchasePriceItem
    from ..models.purchase_price_rule_outcome import PurchasePriceRuleOutcome


T = TypeVar("T", bound="PurchasePriceSimulation")


@_attrs_define
class PurchasePriceSimulation:
    """
    Attributes:
        items (int):
        to_write (PurchasePriceCount):
        already_set (PurchasePriceCount):
        unmatched (PurchasePriceCount):
        ambiguous (int):
        rules (list[PurchasePriceRuleOutcome]):
        ambiguous_items (list[PurchasePriceItem]):
        unmatched_items (list[PurchasePriceItem]):
        next_offset (int | None | Unset):
    """

    items: int
    to_write: PurchasePriceCount
    already_set: PurchasePriceCount
    unmatched: PurchasePriceCount
    ambiguous: int
    rules: list[PurchasePriceRuleOutcome]
    ambiguous_items: list[PurchasePriceItem]
    unmatched_items: list[PurchasePriceItem]
    next_offset: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = self.items

        to_write = self.to_write.to_dict()

        already_set = self.already_set.to_dict()

        unmatched = self.unmatched.to_dict()

        ambiguous = self.ambiguous

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        ambiguous_items = []
        for ambiguous_items_item_data in self.ambiguous_items:
            ambiguous_items_item = ambiguous_items_item_data.to_dict()
            ambiguous_items.append(ambiguous_items_item)

        unmatched_items = []
        for unmatched_items_item_data in self.unmatched_items:
            unmatched_items_item = unmatched_items_item_data.to_dict()
            unmatched_items.append(unmatched_items_item)

        next_offset: int | None | Unset
        if isinstance(self.next_offset, Unset):
            next_offset = UNSET
        else:
            next_offset = self.next_offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "toWrite": to_write,
                "alreadySet": already_set,
                "unmatched": unmatched,
                "ambiguous": ambiguous,
                "rules": rules,
                "ambiguousItems": ambiguous_items,
                "unmatchedItems": unmatched_items,
            }
        )
        if next_offset is not UNSET:
            field_dict["nextOffset"] = next_offset

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.purchase_price_count import PurchasePriceCount
        from ..models.purchase_price_item import PurchasePriceItem
        from ..models.purchase_price_rule_outcome import PurchasePriceRuleOutcome

        d = dict(src_dict)
        items = d.pop("items")

        to_write = PurchasePriceCount.from_dict(d.pop("toWrite"))

        already_set = PurchasePriceCount.from_dict(d.pop("alreadySet"))

        unmatched = PurchasePriceCount.from_dict(d.pop("unmatched"))

        ambiguous = d.pop("ambiguous")

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = PurchasePriceRuleOutcome.from_dict(rules_item_data)

            rules.append(rules_item)

        ambiguous_items = []
        _ambiguous_items = d.pop("ambiguousItems")
        for ambiguous_items_item_data in _ambiguous_items:
            ambiguous_items_item = PurchasePriceItem.from_dict(
                ambiguous_items_item_data
            )

            ambiguous_items.append(ambiguous_items_item)

        unmatched_items = []
        _unmatched_items = d.pop("unmatchedItems")
        for unmatched_items_item_data in _unmatched_items:
            unmatched_items_item = PurchasePriceItem.from_dict(
                unmatched_items_item_data
            )

            unmatched_items.append(unmatched_items_item)

        def _parse_next_offset(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        next_offset = _parse_next_offset(d.pop("nextOffset", UNSET))

        purchase_price_simulation = cls(
            items=items,
            to_write=to_write,
            already_set=already_set,
            unmatched=unmatched,
            ambiguous=ambiguous,
            rules=rules,
            ambiguous_items=ambiguous_items,
            unmatched_items=unmatched_items,
            next_offset=next_offset,
        )

        purchase_price_simulation.additional_properties = d
        return purchase_price_simulation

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
