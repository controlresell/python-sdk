from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ActivityRetrieval")


@_attrs_define
class ActivityRetrieval:
    """
    Attributes:
        fetched_count (int):
        processed_count (int):
    """

    fetched_count: int
    processed_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fetched_count = self.fetched_count

        processed_count = self.processed_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fetchedCount": fetched_count,
                "processedCount": processed_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        fetched_count = d.pop("fetchedCount")

        processed_count = d.pop("processedCount")

        activity_retrieval = cls(
            fetched_count=fetched_count,
            processed_count=processed_count,
        )

        activity_retrieval.additional_properties = d
        return activity_retrieval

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
