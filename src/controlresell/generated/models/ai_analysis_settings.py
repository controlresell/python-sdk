from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AiAnalysisSettings")


@_attrs_define
class AiAnalysisSettings:
    """
    Attributes:
        instructions (str):
        examples_source (str):
        title_examples (list[str]):
        description_examples (list[str]):
        leboncoin_short_description (bool):
    """

    instructions: str
    examples_source: str
    title_examples: list[str]
    description_examples: list[str]
    leboncoin_short_description: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instructions = self.instructions

        examples_source = self.examples_source

        title_examples = self.title_examples

        description_examples = self.description_examples

        leboncoin_short_description = self.leboncoin_short_description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instructions": instructions,
                "examplesSource": examples_source,
                "titleExamples": title_examples,
                "descriptionExamples": description_examples,
                "leboncoinShortDescription": leboncoin_short_description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        instructions = d.pop("instructions")

        examples_source = d.pop("examplesSource")

        title_examples = cast(list[str], d.pop("titleExamples"))

        description_examples = cast(list[str], d.pop("descriptionExamples"))

        leboncoin_short_description = d.pop("leboncoinShortDescription")

        ai_analysis_settings = cls(
            instructions=instructions,
            examples_source=examples_source,
            title_examples=title_examples,
            description_examples=description_examples,
            leboncoin_short_description=leboncoin_short_description,
        )

        ai_analysis_settings.additional_properties = d
        return ai_analysis_settings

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
