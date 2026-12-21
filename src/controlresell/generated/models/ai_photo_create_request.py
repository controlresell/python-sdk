from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiPhotoCreateRequest")


@_attrs_define
class AiPhotoCreateRequest:
    """
    Attributes:
        item_id (int):
        source_file_id (UUID):
        type_ (str):
        instructions (None | str | Unset):
        background_id (None | str | Unset):
        request_id (None | Unset | UUID):
    """

    item_id: int
    source_file_id: UUID
    type_: str
    instructions: None | str | Unset = UNSET
    background_id: None | str | Unset = UNSET
    request_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_id = self.item_id

        source_file_id = str(self.source_file_id)

        type_ = self.type_

        instructions: None | str | Unset
        if isinstance(self.instructions, Unset):
            instructions = UNSET
        else:
            instructions = self.instructions

        background_id: None | str | Unset
        if isinstance(self.background_id, Unset):
            background_id = UNSET
        else:
            background_id = self.background_id

        request_id: None | str | Unset
        if isinstance(self.request_id, Unset):
            request_id = UNSET
        elif isinstance(self.request_id, UUID):
            request_id = str(self.request_id)
        else:
            request_id = self.request_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "itemId": item_id,
                "sourceFileId": source_file_id,
                "type": type_,
            }
        )
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if background_id is not UNSET:
            field_dict["backgroundId"] = background_id
        if request_id is not UNSET:
            field_dict["requestId"] = request_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        item_id = d.pop("itemId")

        source_file_id = UUID(d.pop("sourceFileId"))

        type_ = d.pop("type")

        def _parse_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructions = _parse_instructions(d.pop("instructions", UNSET))

        def _parse_background_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_id = _parse_background_id(d.pop("backgroundId", UNSET))

        def _parse_request_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                request_id_type_0 = UUID(data)

                return request_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        request_id = _parse_request_id(d.pop("requestId", UNSET))

        ai_photo_create_request = cls(
            item_id=item_id,
            source_file_id=source_file_id,
            type_=type_,
            instructions=instructions,
            background_id=background_id,
            request_id=request_id,
        )

        ai_photo_create_request.additional_properties = d
        return ai_photo_create_request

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
