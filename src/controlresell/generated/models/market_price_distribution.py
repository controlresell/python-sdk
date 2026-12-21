from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.market_price_bin import MarketPriceBin


T = TypeVar("T", bound="MarketPriceDistribution")


@_attrs_define
class MarketPriceDistribution:
    """
    Attributes:
        bins (list[MarketPriceBin]):
        total_sales (int):
        scope (str):
    """

    bins: list[MarketPriceBin]
    total_sales: int
    scope: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bins = []
        for bins_item_data in self.bins:
            bins_item = bins_item_data.to_dict()
            bins.append(bins_item)

        total_sales = self.total_sales

        scope = self.scope

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bins": bins,
                "totalSales": total_sales,
                "scope": scope,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.market_price_bin import MarketPriceBin

        d = dict(src_dict)
        bins = []
        _bins = d.pop("bins")
        for bins_item_data in _bins:
            bins_item = MarketPriceBin.from_dict(bins_item_data)

            bins.append(bins_item)

        total_sales = d.pop("totalSales")

        scope = d.pop("scope")

        market_price_distribution = cls(
            bins=bins,
            total_sales=total_sales,
            scope=scope,
        )

        market_price_distribution.additional_properties = d
        return market_price_distribution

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
