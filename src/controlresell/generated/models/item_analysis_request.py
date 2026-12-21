from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ItemAnalysisRequest")


@_attrs_define
class ItemAnalysisRequest:
    """
    Attributes:
        information (None | str | Unset):
        auto_style (bool | None | Unset):
        language (None | str | Unset):
    """

    information: None | str | Unset = UNSET
    auto_style: bool | None | Unset = UNSET
    language: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        information: None | str | Unset
        if isinstance(self.information, Unset):
            information = UNSET
        else:
            information = self.information

        auto_style: bool | None | Unset
        if isinstance(self.auto_style, Unset):
            auto_style = UNSET
        else:
            auto_style = self.auto_style

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if information is not UNSET:
            field_dict["information"] = information
        if auto_style is not UNSET:
            field_dict["autoStyle"] = auto_style
        if language is not UNSET:
            field_dict["language"] = language

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_information(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        information = _parse_information(d.pop("information", UNSET))

        def _parse_auto_style(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_style = _parse_auto_style(d.pop("autoStyle", UNSET))

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

        item_analysis_request = cls(
            information=information,
            auto_style=auto_style,
            language=language,
        )

        item_analysis_request.additional_properties = d
        return item_analysis_request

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
