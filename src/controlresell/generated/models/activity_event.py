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
    from ..models.activity_item import ActivityItem
    from ..models.activity_message import ActivityMessage
    from ..models.activity_price_change import ActivityPriceChange
    from ..models.activity_retrieval import ActivityRetrieval
    from ..models.activity_scenario import ActivityScenario


T = TypeVar("T", bound="ActivityEvent")


@_attrs_define
class ActivityEvent:
    """
    Attributes:
        id (str):
        kind (str):
        status (str):
        at (datetime.datetime):
        planned_at (datetime.datetime | None | Unset):
        origin (None | str | Unset):
        account_id (None | Unset | UUID):
        platform (None | str | Unset):
        item (ActivityItem | None | Unset):
        price_change (ActivityPriceChange | None | Unset):
        failure (ActionFailure | None | Unset):
        cancel_reason (None | str | Unset):
        late_reason (None | str | Unset):
        blocked_until (datetime.datetime | None | Unset):
        message (ActivityMessage | None | Unset):
        offer_status (None | str | Unset):
        retrieval (ActivityRetrieval | None | Unset):
        scenario (ActivityScenario | None | Unset):
        as_draft (bool | None | Unset):
    """

    id: str
    kind: str
    status: str
    at: datetime.datetime
    planned_at: datetime.datetime | None | Unset = UNSET
    origin: None | str | Unset = UNSET
    account_id: None | Unset | UUID = UNSET
    platform: None | str | Unset = UNSET
    item: ActivityItem | None | Unset = UNSET
    price_change: ActivityPriceChange | None | Unset = UNSET
    failure: ActionFailure | None | Unset = UNSET
    cancel_reason: None | str | Unset = UNSET
    late_reason: None | str | Unset = UNSET
    blocked_until: datetime.datetime | None | Unset = UNSET
    message: ActivityMessage | None | Unset = UNSET
    offer_status: None | str | Unset = UNSET
    retrieval: ActivityRetrieval | None | Unset = UNSET
    scenario: ActivityScenario | None | Unset = UNSET
    as_draft: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_failure import ActionFailure
        from ..models.activity_item import ActivityItem
        from ..models.activity_message import ActivityMessage
        from ..models.activity_price_change import ActivityPriceChange
        from ..models.activity_retrieval import ActivityRetrieval
        from ..models.activity_scenario import ActivityScenario

        id = self.id

        kind = self.kind

        status = self.status

        at = self.at.isoformat()

        planned_at: None | str | Unset
        if isinstance(self.planned_at, Unset):
            planned_at = UNSET
        elif isinstance(self.planned_at, datetime.datetime):
            planned_at = self.planned_at.isoformat()
        else:
            planned_at = self.planned_at

        origin: None | str | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        else:
            origin = self.origin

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

        item: dict[str, Any] | None | Unset
        if isinstance(self.item, Unset):
            item = UNSET
        elif isinstance(self.item, ActivityItem):
            item = self.item.to_dict()
        else:
            item = self.item

        price_change: dict[str, Any] | None | Unset
        if isinstance(self.price_change, Unset):
            price_change = UNSET
        elif isinstance(self.price_change, ActivityPriceChange):
            price_change = self.price_change.to_dict()
        else:
            price_change = self.price_change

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

        late_reason: None | str | Unset
        if isinstance(self.late_reason, Unset):
            late_reason = UNSET
        else:
            late_reason = self.late_reason

        blocked_until: None | str | Unset
        if isinstance(self.blocked_until, Unset):
            blocked_until = UNSET
        elif isinstance(self.blocked_until, datetime.datetime):
            blocked_until = self.blocked_until.isoformat()
        else:
            blocked_until = self.blocked_until

        message: dict[str, Any] | None | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        elif isinstance(self.message, ActivityMessage):
            message = self.message.to_dict()
        else:
            message = self.message

        offer_status: None | str | Unset
        if isinstance(self.offer_status, Unset):
            offer_status = UNSET
        else:
            offer_status = self.offer_status

        retrieval: dict[str, Any] | None | Unset
        if isinstance(self.retrieval, Unset):
            retrieval = UNSET
        elif isinstance(self.retrieval, ActivityRetrieval):
            retrieval = self.retrieval.to_dict()
        else:
            retrieval = self.retrieval

        scenario: dict[str, Any] | None | Unset
        if isinstance(self.scenario, Unset):
            scenario = UNSET
        elif isinstance(self.scenario, ActivityScenario):
            scenario = self.scenario.to_dict()
        else:
            scenario = self.scenario

        as_draft: bool | None | Unset
        if isinstance(self.as_draft, Unset):
            as_draft = UNSET
        else:
            as_draft = self.as_draft

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "status": status,
                "at": at,
            }
        )
        if planned_at is not UNSET:
            field_dict["plannedAt"] = planned_at
        if origin is not UNSET:
            field_dict["origin"] = origin
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if item is not UNSET:
            field_dict["item"] = item
        if price_change is not UNSET:
            field_dict["priceChange"] = price_change
        if failure is not UNSET:
            field_dict["failure"] = failure
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if late_reason is not UNSET:
            field_dict["lateReason"] = late_reason
        if blocked_until is not UNSET:
            field_dict["blockedUntil"] = blocked_until
        if message is not UNSET:
            field_dict["message"] = message
        if offer_status is not UNSET:
            field_dict["offerStatus"] = offer_status
        if retrieval is not UNSET:
            field_dict["retrieval"] = retrieval
        if scenario is not UNSET:
            field_dict["scenario"] = scenario
        if as_draft is not UNSET:
            field_dict["asDraft"] = as_draft

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.action_failure import ActionFailure
        from ..models.activity_item import ActivityItem
        from ..models.activity_message import ActivityMessage
        from ..models.activity_price_change import ActivityPriceChange
        from ..models.activity_retrieval import ActivityRetrieval
        from ..models.activity_scenario import ActivityScenario

        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind")

        status = d.pop("status")

        at = datetime.datetime.fromisoformat(d.pop("at"))

        def _parse_planned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                planned_at_type_0 = datetime.datetime.fromisoformat(data)

                return planned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        planned_at = _parse_planned_at(d.pop("plannedAt", UNSET))

        def _parse_origin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin = _parse_origin(d.pop("origin", UNSET))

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

        def _parse_item(data: object) -> ActivityItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                item_type_0 = ActivityItem.from_dict(data)

                return item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActivityItem | None | Unset, data)

        item = _parse_item(d.pop("item", UNSET))

        def _parse_price_change(data: object) -> ActivityPriceChange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_change_type_0 = ActivityPriceChange.from_dict(data)

                return price_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActivityPriceChange | None | Unset, data)

        price_change = _parse_price_change(d.pop("priceChange", UNSET))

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

        def _parse_late_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        late_reason = _parse_late_reason(d.pop("lateReason", UNSET))

        def _parse_blocked_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                blocked_until_type_0 = datetime.datetime.fromisoformat(data)

                return blocked_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        blocked_until = _parse_blocked_until(d.pop("blockedUntil", UNSET))

        def _parse_message(data: object) -> ActivityMessage | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                message_type_0 = ActivityMessage.from_dict(data)

                return message_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActivityMessage | None | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        def _parse_offer_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_status = _parse_offer_status(d.pop("offerStatus", UNSET))

        def _parse_retrieval(data: object) -> ActivityRetrieval | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                retrieval_type_0 = ActivityRetrieval.from_dict(data)

                return retrieval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActivityRetrieval | None | Unset, data)

        retrieval = _parse_retrieval(d.pop("retrieval", UNSET))

        def _parse_scenario(data: object) -> ActivityScenario | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scenario_type_0 = ActivityScenario.from_dict(data)

                return scenario_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActivityScenario | None | Unset, data)

        scenario = _parse_scenario(d.pop("scenario", UNSET))

        def _parse_as_draft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        as_draft = _parse_as_draft(d.pop("asDraft", UNSET))

        activity_event = cls(
            id=id,
            kind=kind,
            status=status,
            at=at,
            planned_at=planned_at,
            origin=origin,
            account_id=account_id,
            platform=platform,
            item=item,
            price_change=price_change,
            failure=failure,
            cancel_reason=cancel_reason,
            late_reason=late_reason,
            blocked_until=blocked_until,
            message=message,
            offer_status=offer_status,
            retrieval=retrieval,
            scenario=scenario,
            as_draft=as_draft,
        )

        activity_event.additional_properties = d
        return activity_event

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
