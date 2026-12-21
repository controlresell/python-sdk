from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiAnalysisSettingsUpdateRequest")


@_attrs_define
class AiAnalysisSettingsUpdateRequest:
    """
    Attributes:
        instructions (str):
        examples_source (str):
        title_examples (list[str] | Unset):
        description_examples (list[str] | Unset):
        leboncoin_short_description (bool | None | Unset):
    """

    instructions: str
    examples_source: str
    title_examples: list[str] | Unset = UNSET
    description_examples: list[str] | Unset = UNSET
    leboncoin_short_description: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instructions = self.instructions

        examples_source = self.examples_source

        title_examples: list[str] | Unset = UNSET
        if not isinstance(self.title_examples, Unset):
            title_examples = self.title_examples

        description_examples: list[str] | Unset = UNSET
        if not isinstance(self.description_examples, Unset):
            description_examples = self.description_examples

        leboncoin_short_description: bool | None | Unset
        if isinstance(self.leboncoin_short_description, Unset):
            leboncoin_short_description = UNSET
        else:
            leboncoin_short_description = self.leboncoin_short_description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instructions": instructions,
                "examplesSource": examples_source,
            }
        )
        if title_examples is not UNSET:
            field_dict["titleExamples"] = title_examples
        if description_examples is not UNSET:
            field_dict["descriptionExamples"] = description_examples
        if leboncoin_short_description is not UNSET:
            field_dict["leboncoinShortDescription"] = leboncoin_short_description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        instructions = d.pop("instructions")

        examples_source = d.pop("examplesSource")

        title_examples = cast(list[str], d.pop("titleExamples", UNSET))

        description_examples = cast(list[str], d.pop("descriptionExamples", UNSET))

        def _parse_leboncoin_short_description(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        leboncoin_short_description = _parse_leboncoin_short_description(
            d.pop("leboncoinShortDescription", UNSET)
        )

        ai_analysis_settings_update_request = cls(
            instructions=instructions,
            examples_source=examples_source,
            title_examples=title_examples,
            description_examples=description_examples,
            leboncoin_short_description=leboncoin_short_description,
        )

        ai_analysis_settings_update_request.additional_properties = d
        return ai_analysis_settings_update_request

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
