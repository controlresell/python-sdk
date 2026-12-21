from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LabelSettingsUpdateRequest")


@_attrs_define
class LabelSettingsUpdateRequest:
    """
    Attributes:
        disable_automatic_label_creation (bool):
        drop_off_type (str):
        title_type (str):
    """

    disable_automatic_label_creation: bool
    drop_off_type: str
    title_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        disable_automatic_label_creation = self.disable_automatic_label_creation

        drop_off_type = self.drop_off_type

        title_type = self.title_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "disableAutomaticLabelCreation": disable_automatic_label_creation,
                "dropOffType": drop_off_type,
                "titleType": title_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        disable_automatic_label_creation = d.pop("disableAutomaticLabelCreation")

        drop_off_type = d.pop("dropOffType")

        title_type = d.pop("titleType")

        label_settings_update_request = cls(
            disable_automatic_label_creation=disable_automatic_label_creation,
            drop_off_type=drop_off_type,
            title_type=title_type,
        )

        label_settings_update_request.additional_properties = d
        return label_settings_update_request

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
