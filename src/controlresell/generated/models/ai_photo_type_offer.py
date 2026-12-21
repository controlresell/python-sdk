from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AiPhotoTypeOffer")


@_attrs_define
class AiPhotoTypeOffer:
    """
    Attributes:
        type_ (str):
        credits_ (int):
        ai_generated (bool):
        worn (bool):
        available (bool):
    """

    type_: str
    credits_: int
    ai_generated: bool
    worn: bool
    available: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        credits_ = self.credits_

        ai_generated = self.ai_generated

        worn = self.worn

        available = self.available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "credits": credits_,
                "aiGenerated": ai_generated,
                "worn": worn,
                "available": available,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        credits_ = d.pop("credits")

        ai_generated = d.pop("aiGenerated")

        worn = d.pop("worn")

        available = d.pop("available")

        ai_photo_type_offer = cls(
            type_=type_,
            credits_=credits_,
            ai_generated=ai_generated,
            worn=worn,
            available=available,
        )

        ai_photo_type_offer.additional_properties = d
        return ai_photo_type_offer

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
