from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_failure import ActionFailure


T = TypeVar("T", bound="ItemHistoryEntry")


@_attrs_define
class ItemHistoryEntry:
    """
    Attributes:
        id (UUID):
        item_id (int):
        type_ (str):
        created_at (datetime.datetime):
        scheduled_for (datetime.datetime | None | Unset):
        account_id (None | Unset | UUID):
        platform (None | str | Unset):
        related_entry_id (None | Unset | UUID):
        platform_listing_id (None | str | Unset):
        failure (ActionFailure | None | Unset):
        cancel_reason (None | str | Unset):
    """

    id: UUID
    item_id: int
    type_: str
    created_at: datetime.datetime
    scheduled_for: datetime.datetime | None | Unset = UNSET
    account_id: None | Unset | UUID = UNSET
    platform: None | str | Unset = UNSET
    related_entry_id: None | Unset | UUID = UNSET
    platform_listing_id: None | str | Unset = UNSET
    failure: ActionFailure | None | Unset = UNSET
    cancel_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_failure import ActionFailure

        id = str(self.id)

        item_id = self.item_id

        type_ = self.type_

        created_at = self.created_at.isoformat()

        scheduled_for: None | str | Unset
        if isinstance(self.scheduled_for, Unset):
            scheduled_for = UNSET
        elif isinstance(self.scheduled_for, datetime.datetime):
            scheduled_for = self.scheduled_for.isoformat()
        else:
            scheduled_for = self.scheduled_for

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        elif isinstance(self.account_id, UUID):
            account_id = str(self.account_id)
        else:
            account_id = self.account_id

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        else:
            platform = self.platform

        related_entry_id: None | str | Unset
        if isinstance(self.related_entry_id, Unset):
            related_entry_id = UNSET
        elif isinstance(self.related_entry_id, UUID):
            related_entry_id = str(self.related_entry_id)
        else:
            related_entry_id = self.related_entry_id

        platform_listing_id: None | str | Unset
        if isinstance(self.platform_listing_id, Unset):
            platform_listing_id = UNSET
        else:
            platform_listing_id = self.platform_listing_id

        failure: dict[str, Any] | None | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        elif isinstance(self.failure, ActionFailure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "itemId": item_id,
                "type": type_,
                "createdAt": created_at,
            }
        )
        if scheduled_for is not UNSET:
            field_dict["scheduledFor"] = scheduled_for
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if related_entry_id is not UNSET:
            field_dict["relatedEntryId"] = related_entry_id
        if platform_listing_id is not UNSET:
            field_dict["platformListingId"] = platform_listing_id
        if failure is not UNSET:
            field_dict["failure"] = failure
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.action_failure import ActionFailure

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        item_id = d.pop("itemId")

        type_ = d.pop("type")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_scheduled_for(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_for_type_0 = datetime.datetime.fromisoformat(data)

                return scheduled_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scheduled_for = _parse_scheduled_for(d.pop("scheduledFor", UNSET))

        def _parse_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                account_id_type_0 = UUID(data)

                return account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))

        def _parse_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))

        def _parse_related_entry_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                related_entry_id_type_0 = UUID(data)

                return related_entry_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        related_entry_id = _parse_related_entry_id(d.pop("relatedEntryId", UNSET))

        def _parse_platform_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        platform_listing_id = _parse_platform_listing_id(
            d.pop("platformListingId", UNSET)
        )

        def _parse_failure(data: object) -> ActionFailure | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = ActionFailure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActionFailure | None | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))

        item_history_entry = cls(
            id=id,
            item_id=item_id,
            type_=type_,
            created_at=created_at,
            scheduled_for=scheduled_for,
            account_id=account_id,
            platform=platform,
            related_entry_id=related_entry_id,
            platform_listing_id=platform_listing_id,
            failure=failure,
            cancel_reason=cancel_reason,
        )

        item_history_entry.additional_properties = d
        return item_history_entry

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
