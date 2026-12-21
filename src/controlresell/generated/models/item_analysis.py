from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.item import Item


T = TypeVar("T", bound="ItemAnalysis")


@_attrs_define
class ItemAnalysis:
    """
    Attributes:
        item_id (int):
        status (str):
        analysis_id (None | Unset | UUID):
        item (Item | None | Unset):
    """

    item_id: int
    status: str
    analysis_id: None | Unset | UUID = UNSET
    item: Item | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.item import Item

        item_id = self.item_id

        status = self.status

        analysis_id: None | str | Unset
        if isinstance(self.analysis_id, Unset):
            analysis_id = UNSET
        elif isinstance(self.analysis_id, UUID):
            analysis_id = str(self.analysis_id)
        else:
            analysis_id = self.analysis_id

        item: dict[str, Any] | None | Unset
        if isinstance(self.item, Unset):
            item = UNSET
        elif isinstance(self.item, Item):
            item = self.item.to_dict()
        else:
            item = self.item

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "itemId": item_id,
                "status": status,
            }
        )
        if analysis_id is not UNSET:
            field_dict["analysisId"] = analysis_id
        if item is not UNSET:
            field_dict["item"] = item

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.item import Item

        d = dict(src_dict)
        item_id = d.pop("itemId")

        status = d.pop("status")

        def _parse_analysis_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                analysis_id_type_0 = UUID(data)

                return analysis_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        analysis_id = _parse_analysis_id(d.pop("analysisId", UNSET))

        def _parse_item(data: object) -> Item | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                item_type_0 = Item.from_dict(data)

                return item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Item | None | Unset, data)

        item = _parse_item(d.pop("item", UNSET))

        item_analysis = cls(
            item_id=item_id,
            status=status,
            analysis_id=analysis_id,
            item=item,
        )

        item_analysis.additional_properties = d
        return item_analysis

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
