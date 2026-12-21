from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money
    from ..models.subscription_feature import SubscriptionFeature
    from ..models.subscription_limit import SubscriptionLimit
    from ..models.subscription_plan import SubscriptionPlan


T = TypeVar("T", bound="Subscription")


@_attrs_define
class Subscription:
    """
    Attributes:
        state (str):
        plans (list[SubscriptionPlan]):
        limits (list[SubscriptionLimit]):
        features (list[SubscriptionFeature]):
        trial_days_remaining (int | None | Unset):
        current_period_end (datetime.datetime | None | Unset):
        cancel_at (datetime.datetime | None | Unset):
        pause_starts_at (datetime.datetime | None | Unset):
        resumes_at (datetime.datetime | None | Unset):
        billing_interval (None | str | Unset):
        renewal_amount (Money | None | Unset):
    """

    state: str
    plans: list[SubscriptionPlan]
    limits: list[SubscriptionLimit]
    features: list[SubscriptionFeature]
    trial_days_remaining: int | None | Unset = UNSET
    current_period_end: datetime.datetime | None | Unset = UNSET
    cancel_at: datetime.datetime | None | Unset = UNSET
    pause_starts_at: datetime.datetime | None | Unset = UNSET
    resumes_at: datetime.datetime | None | Unset = UNSET
    billing_interval: None | str | Unset = UNSET
    renewal_amount: Money | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        state = self.state

        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        limits = []
        for limits_item_data in self.limits:
            limits_item = limits_item_data.to_dict()
            limits.append(limits_item)

        features = []
        for features_item_data in self.features:
            features_item = features_item_data.to_dict()
            features.append(features_item)

        trial_days_remaining: int | None | Unset
        if isinstance(self.trial_days_remaining, Unset):
            trial_days_remaining = UNSET
        else:
            trial_days_remaining = self.trial_days_remaining

        current_period_end: None | str | Unset
        if isinstance(self.current_period_end, Unset):
            current_period_end = UNSET
        elif isinstance(self.current_period_end, datetime.datetime):
            current_period_end = self.current_period_end.isoformat()
        else:
            current_period_end = self.current_period_end

        cancel_at: None | str | Unset
        if isinstance(self.cancel_at, Unset):
            cancel_at = UNSET
        elif isinstance(self.cancel_at, datetime.datetime):
            cancel_at = self.cancel_at.isoformat()
        else:
            cancel_at = self.cancel_at

        pause_starts_at: None | str | Unset
        if isinstance(self.pause_starts_at, Unset):
            pause_starts_at = UNSET
        elif isinstance(self.pause_starts_at, datetime.datetime):
            pause_starts_at = self.pause_starts_at.isoformat()
        else:
            pause_starts_at = self.pause_starts_at

        resumes_at: None | str | Unset
        if isinstance(self.resumes_at, Unset):
            resumes_at = UNSET
        elif isinstance(self.resumes_at, datetime.datetime):
            resumes_at = self.resumes_at.isoformat()
        else:
            resumes_at = self.resumes_at

        billing_interval: None | str | Unset
        if isinstance(self.billing_interval, Unset):
            billing_interval = UNSET
        else:
            billing_interval = self.billing_interval

        renewal_amount: dict[str, Any] | None | Unset
        if isinstance(self.renewal_amount, Unset):
            renewal_amount = UNSET
        elif isinstance(self.renewal_amount, Money):
            renewal_amount = self.renewal_amount.to_dict()
        else:
            renewal_amount = self.renewal_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
                "plans": plans,
                "limits": limits,
                "features": features,
            }
        )
        if trial_days_remaining is not UNSET:
            field_dict["trialDaysRemaining"] = trial_days_remaining
        if current_period_end is not UNSET:
            field_dict["currentPeriodEnd"] = current_period_end
        if cancel_at is not UNSET:
            field_dict["cancelAt"] = cancel_at
        if pause_starts_at is not UNSET:
            field_dict["pauseStartsAt"] = pause_starts_at
        if resumes_at is not UNSET:
            field_dict["resumesAt"] = resumes_at
        if billing_interval is not UNSET:
            field_dict["billingInterval"] = billing_interval
        if renewal_amount is not UNSET:
            field_dict["renewalAmount"] = renewal_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money
        from ..models.subscription_feature import SubscriptionFeature
        from ..models.subscription_limit import SubscriptionLimit
        from ..models.subscription_plan import SubscriptionPlan

        d = dict(src_dict)
        state = d.pop("state")

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = SubscriptionPlan.from_dict(plans_item_data)

            plans.append(plans_item)

        limits = []
        _limits = d.pop("limits")
        for limits_item_data in _limits:
            limits_item = SubscriptionLimit.from_dict(limits_item_data)

            limits.append(limits_item)

        features = []
        _features = d.pop("features")
        for features_item_data in _features:
            features_item = SubscriptionFeature.from_dict(features_item_data)

            features.append(features_item)

        def _parse_trial_days_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trial_days_remaining = _parse_trial_days_remaining(
            d.pop("trialDaysRemaining", UNSET)
        )

        def _parse_current_period_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_period_end_type_0 = datetime.datetime.fromisoformat(data)

                return current_period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        current_period_end = _parse_current_period_end(d.pop("currentPeriodEnd", UNSET))

        def _parse_cancel_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancel_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancel_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancel_at = _parse_cancel_at(d.pop("cancelAt", UNSET))

        def _parse_pause_starts_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pause_starts_at_type_0 = datetime.datetime.fromisoformat(data)

                return pause_starts_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        pause_starts_at = _parse_pause_starts_at(d.pop("pauseStartsAt", UNSET))

        def _parse_resumes_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resumes_at_type_0 = datetime.datetime.fromisoformat(data)

                return resumes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resumes_at = _parse_resumes_at(d.pop("resumesAt", UNSET))

        def _parse_billing_interval(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_interval = _parse_billing_interval(d.pop("billingInterval", UNSET))

        def _parse_renewal_amount(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                renewal_amount_type_0 = Money.from_dict(data)

                return renewal_amount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        renewal_amount = _parse_renewal_amount(d.pop("renewalAmount", UNSET))

        subscription = cls(
            state=state,
            plans=plans,
            limits=limits,
            features=features,
            trial_days_remaining=trial_days_remaining,
            current_period_end=current_period_end,
            cancel_at=cancel_at,
            pause_starts_at=pause_starts_at,
            resumes_at=resumes_at,
            billing_interval=billing_interval,
            renewal_amount=renewal_amount,
        )

        subscription.additional_properties = d
        return subscription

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
