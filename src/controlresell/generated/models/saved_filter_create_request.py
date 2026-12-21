from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.saved_filter_criteria import SavedFilterCriteria


T = TypeVar("T", bound="SavedFilterCreateRequest")


@_attrs_define
class SavedFilterCreateRequest:
    """
    Attributes:
        criteria (SavedFilterCriteria):
    """

    criteria: SavedFilterCriteria
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        criteria = self.criteria.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "criteria": criteria,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.saved_filter_criteria import SavedFilterCriteria

        d = dict(src_dict)
        criteria = SavedFilterCriteria.from_dict(d.pop("criteria"))

        saved_filter_create_request = cls(
            criteria=criteria,
        )

        saved_filter_create_request.additional_properties = d
        return saved_filter_create_request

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
