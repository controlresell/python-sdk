from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.purchase_price_skip import PurchasePriceSkip
    from ..models.purchase_price_write import PurchasePriceWrite


T = TypeVar("T", bound="PurchasePriceApplication")


@_attrs_define
class PurchasePriceApplication:
    """
    Attributes:
        written (int):
        remaining (int):
        items (list[PurchasePriceWrite]):
        skipped (list[PurchasePriceSkip]):
        errors (list[PurchasePriceSkip]):
    """

    written: int
    remaining: int
    items: list[PurchasePriceWrite]
    skipped: list[PurchasePriceSkip]
    errors: list[PurchasePriceSkip]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        written = self.written

        remaining = self.remaining

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        skipped = []
        for skipped_item_data in self.skipped:
            skipped_item = skipped_item_data.to_dict()
            skipped.append(skipped_item)

        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "written": written,
                "remaining": remaining,
                "items": items,
                "skipped": skipped,
                "errors": errors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.purchase_price_skip import PurchasePriceSkip
        from ..models.purchase_price_write import PurchasePriceWrite

        d = dict(src_dict)
        written = d.pop("written")

        remaining = d.pop("remaining")

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = PurchasePriceWrite.from_dict(items_item_data)

            items.append(items_item)

        skipped = []
        _skipped = d.pop("skipped")
        for skipped_item_data in _skipped:
            skipped_item = PurchasePriceSkip.from_dict(skipped_item_data)

            skipped.append(skipped_item)

        errors = []
        _errors = d.pop("errors")
        for errors_item_data in _errors:
            errors_item = PurchasePriceSkip.from_dict(errors_item_data)

            errors.append(errors_item)

        purchase_price_application = cls(
            written=written,
            remaining=remaining,
            items=items,
            skipped=skipped,
            errors=errors,
        )

        purchase_price_application.additional_properties = d
        return purchase_price_application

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
