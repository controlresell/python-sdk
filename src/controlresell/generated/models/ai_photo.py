from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file import File


T = TypeVar("T", bound="AiPhoto")


@_attrs_define
class AiPhoto:
    """
    Attributes:
        id (UUID):
        source_file_id (UUID):
        type_ (str):
        credits_ (int):
        status (str):
        ai_generated (bool):
        condition_checked (bool):
        created_at (datetime.datetime):
        item_id (int | None | Unset):
        instructions (None | str | Unset):
        failure_reason (None | str | Unset):
        photo (File | None | Unset):
        background_id (None | str | Unset):
        closed_at (datetime.datetime | None | Unset):
    """

    id: UUID
    source_file_id: UUID
    type_: str
    credits_: int
    status: str
    ai_generated: bool
    condition_checked: bool
    created_at: datetime.datetime
    item_id: int | None | Unset = UNSET
    instructions: None | str | Unset = UNSET
    failure_reason: None | str | Unset = UNSET
    photo: File | None | Unset = UNSET
    background_id: None | str | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.file import File

        id = str(self.id)

        source_file_id = str(self.source_file_id)

        type_ = self.type_

        credits_ = self.credits_

        status = self.status

        ai_generated = self.ai_generated

        condition_checked = self.condition_checked

        created_at = self.created_at.isoformat()

        item_id: int | None | Unset
        if isinstance(self.item_id, Unset):
            item_id = UNSET
        else:
            item_id = self.item_id

        instructions: None | str | Unset
        if isinstance(self.instructions, Unset):
            instructions = UNSET
        else:
            instructions = self.instructions

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = self.failure_reason

        photo: dict[str, Any] | None | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        elif isinstance(self.photo, File):
            photo = self.photo.to_dict()
        else:
            photo = self.photo

        background_id: None | str | Unset
        if isinstance(self.background_id, Unset):
            background_id = UNSET
        else:
            background_id = self.background_id

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sourceFileId": source_file_id,
                "type": type_,
                "credits": credits_,
                "status": status,
                "aiGenerated": ai_generated,
                "conditionChecked": condition_checked,
                "createdAt": created_at,
            }
        )
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason
        if photo is not UNSET:
            field_dict["photo"] = photo
        if background_id is not UNSET:
            field_dict["backgroundId"] = background_id
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.file import File

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        source_file_id = UUID(d.pop("sourceFileId"))

        type_ = d.pop("type")

        credits_ = d.pop("credits")

        status = d.pop("status")

        ai_generated = d.pop("aiGenerated")

        condition_checked = d.pop("conditionChecked")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_item_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        item_id = _parse_item_id(d.pop("itemId", UNSET))

        def _parse_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructions = _parse_instructions(d.pop("instructions", UNSET))

        def _parse_failure_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason", UNSET))

        def _parse_photo(data: object) -> File | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                photo_type_0 = File.from_dict(data)

                return photo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(File | None | Unset, data)

        photo = _parse_photo(d.pop("photo", UNSET))

        def _parse_background_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_id = _parse_background_id(d.pop("backgroundId", UNSET))

        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)

                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))

        ai_photo = cls(
            id=id,
            source_file_id=source_file_id,
            type_=type_,
            credits_=credits_,
            status=status,
            ai_generated=ai_generated,
            condition_checked=condition_checked,
            created_at=created_at,
            item_id=item_id,
            instructions=instructions,
            failure_reason=failure_reason,
            photo=photo,
            background_id=background_id,
            closed_at=closed_at,
        )

        ai_photo.additional_properties = d
        return ai_photo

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
