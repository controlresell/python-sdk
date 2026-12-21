from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="GoalsUpdateRequest")


@_attrs_define
class GoalsUpdateRequest:
    """
    Attributes:
        monthly_revenue (Money | None | Unset):
        daily_publications (int | None | Unset):
    """

    monthly_revenue: Money | None | Unset = UNSET
    daily_publications: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        monthly_revenue: dict[str, Any] | None | Unset
        if isinstance(self.monthly_revenue, Unset):
            monthly_revenue = UNSET
        elif isinstance(self.monthly_revenue, Money):
            monthly_revenue = self.monthly_revenue.to_dict()
        else:
            monthly_revenue = self.monthly_revenue

        daily_publications: int | None | Unset
        if isinstance(self.daily_publications, Unset):
            daily_publications = UNSET
        else:
            daily_publications = self.daily_publications

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if monthly_revenue is not UNSET:
            field_dict["monthlyRevenue"] = monthly_revenue
        if daily_publications is not UNSET:
            field_dict["dailyPublications"] = daily_publications

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)

        def _parse_monthly_revenue(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_revenue_type_0 = Money.from_dict(data)

                return monthly_revenue_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        monthly_revenue = _parse_monthly_revenue(d.pop("monthlyRevenue", UNSET))

        def _parse_daily_publications(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        daily_publications = _parse_daily_publications(
            d.pop("dailyPublications", UNSET)
        )

        goals_update_request = cls(
            monthly_revenue=monthly_revenue,
            daily_publications=daily_publications,
        )

        goals_update_request.additional_properties = d
        return goals_update_request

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
