from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ai_photo_type_offer import AiPhotoTypeOffer


T = TypeVar("T", bound="AiPhotoOffer")


@_attrs_define
class AiPhotoOffer:
    """
    Attributes:
        types (list[AiPhotoTypeOffer]):
        consent_given (bool):
    """

    types: list[AiPhotoTypeOffer]
    consent_given: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        types = []
        for types_item_data in self.types:
            types_item = types_item_data.to_dict()
            types.append(types_item)

        consent_given = self.consent_given

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "types": types,
                "consentGiven": consent_given,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_photo_type_offer import AiPhotoTypeOffer

        d = dict(src_dict)
        types = []
        _types = d.pop("types")
        for types_item_data in _types:
            types_item = AiPhotoTypeOffer.from_dict(types_item_data)

            types.append(types_item)

        consent_given = d.pop("consentGiven")

        ai_photo_offer = cls(
            types=types,
            consent_given=consent_given,
        )

        ai_photo_offer.additional_properties = d
        return ai_photo_offer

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
