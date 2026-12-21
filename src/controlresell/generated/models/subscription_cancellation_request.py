from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscriptionCancellationRequest")


@_attrs_define
class SubscriptionCancellationRequest:
    """
    Attributes:
        reason (str):
        comment (None | str | Unset):
        competitor (None | str | Unset):
        missing_feature (None | str | Unset):
    """

    reason: str
    comment: None | str | Unset = UNSET
    competitor: None | str | Unset = UNSET
    missing_feature: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        competitor: None | str | Unset
        if isinstance(self.competitor, Unset):
            competitor = UNSET
        else:
            competitor = self.competitor

        missing_feature: None | str | Unset
        if isinstance(self.missing_feature, Unset):
            missing_feature = UNSET
        else:
            missing_feature = self.missing_feature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )
        if comment is not UNSET:
            field_dict["comment"] = comment
        if competitor is not UNSET:
            field_dict["competitor"] = competitor
        if missing_feature is not UNSET:
            field_dict["missingFeature"] = missing_feature

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = d.pop("reason")

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))

        def _parse_competitor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        competitor = _parse_competitor(d.pop("competitor", UNSET))

        def _parse_missing_feature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        missing_feature = _parse_missing_feature(d.pop("missingFeature", UNSET))

        subscription_cancellation_request = cls(
            reason=reason,
            comment=comment,
            competitor=competitor,
            missing_feature=missing_feature,
        )

        subscription_cancellation_request.additional_properties = d
        return subscription_cancellation_request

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
