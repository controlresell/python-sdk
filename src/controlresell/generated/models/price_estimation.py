from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.market_price_distribution import MarketPriceDistribution
    from ..models.money import Money
    from ..models.money_range import MoneyRange
    from ..models.price_estimation_point import PriceEstimationPoint


T = TypeVar("T", bound="PriceEstimation")


@_attrs_define
class PriceEstimation:
    """
    Attributes:
        listing_price (Money):
        net_price (Money):
        from_model (bool):
        evaluated_price (Money):
        price_range (MoneyRange):
        model_version (None | str | Unset):
        sale_probability_30_d (float | None | Unset):
        median_days (float | None | Unset):
        median_beyond_days (int | None | Unset):
        curve (list[PriceEstimationPoint] | None | Unset):
        distribution (MarketPriceDistribution | None | Unset):
    """

    listing_price: Money
    net_price: Money
    from_model: bool
    evaluated_price: Money
    price_range: MoneyRange
    model_version: None | str | Unset = UNSET
    sale_probability_30_d: float | None | Unset = UNSET
    median_days: float | None | Unset = UNSET
    median_beyond_days: int | None | Unset = UNSET
    curve: list[PriceEstimationPoint] | None | Unset = UNSET
    distribution: MarketPriceDistribution | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.market_price_distribution import MarketPriceDistribution

        listing_price = self.listing_price.to_dict()

        net_price = self.net_price.to_dict()

        from_model = self.from_model

        evaluated_price = self.evaluated_price.to_dict()

        price_range = self.price_range.to_dict()

        model_version: None | str | Unset
        if isinstance(self.model_version, Unset):
            model_version = UNSET
        else:
            model_version = self.model_version

        sale_probability_30_d: float | None | Unset
        if isinstance(self.sale_probability_30_d, Unset):
            sale_probability_30_d = UNSET
        else:
            sale_probability_30_d = self.sale_probability_30_d

        median_days: float | None | Unset
        if isinstance(self.median_days, Unset):
            median_days = UNSET
        else:
            median_days = self.median_days

        median_beyond_days: int | None | Unset
        if isinstance(self.median_beyond_days, Unset):
            median_beyond_days = UNSET
        else:
            median_beyond_days = self.median_beyond_days

        curve: list[dict[str, Any]] | None | Unset
        if isinstance(self.curve, Unset):
            curve = UNSET
        elif isinstance(self.curve, list):
            curve = []
            for curve_type_0_item_data in self.curve:
                curve_type_0_item = curve_type_0_item_data.to_dict()
                curve.append(curve_type_0_item)

        else:
            curve = self.curve

        distribution: dict[str, Any] | None | Unset
        if isinstance(self.distribution, Unset):
            distribution = UNSET
        elif isinstance(self.distribution, MarketPriceDistribution):
            distribution = self.distribution.to_dict()
        else:
            distribution = self.distribution

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "listingPrice": listing_price,
                "netPrice": net_price,
                "fromModel": from_model,
                "evaluatedPrice": evaluated_price,
                "priceRange": price_range,
            }
        )
        if model_version is not UNSET:
            field_dict["modelVersion"] = model_version
        if sale_probability_30_d is not UNSET:
            field_dict["saleProbability30d"] = sale_probability_30_d
        if median_days is not UNSET:
            field_dict["medianDays"] = median_days
        if median_beyond_days is not UNSET:
            field_dict["medianBeyondDays"] = median_beyond_days
        if curve is not UNSET:
            field_dict["curve"] = curve
        if distribution is not UNSET:
            field_dict["distribution"] = distribution

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.market_price_distribution import MarketPriceDistribution
        from ..models.money import Money
        from ..models.money_range import MoneyRange
        from ..models.price_estimation_point import PriceEstimationPoint

        d = dict(src_dict)
        listing_price = Money.from_dict(d.pop("listingPrice"))

        net_price = Money.from_dict(d.pop("netPrice"))

        from_model = d.pop("fromModel")

        evaluated_price = Money.from_dict(d.pop("evaluatedPrice"))

        price_range = MoneyRange.from_dict(d.pop("priceRange"))

        def _parse_model_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_version = _parse_model_version(d.pop("modelVersion", UNSET))

        def _parse_sale_probability_30_d(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sale_probability_30_d = _parse_sale_probability_30_d(
            d.pop("saleProbability30d", UNSET)
        )

        def _parse_median_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_days = _parse_median_days(d.pop("medianDays", UNSET))

        def _parse_median_beyond_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        median_beyond_days = _parse_median_beyond_days(d.pop("medianBeyondDays", UNSET))

        def _parse_curve(data: object) -> list[PriceEstimationPoint] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                curve_type_0 = []
                _curve_type_0 = data
                for curve_type_0_item_data in _curve_type_0:
                    curve_type_0_item = PriceEstimationPoint.from_dict(
                        curve_type_0_item_data
                    )

                    curve_type_0.append(curve_type_0_item)

                return curve_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PriceEstimationPoint] | None | Unset, data)

        curve = _parse_curve(d.pop("curve", UNSET))

        def _parse_distribution(data: object) -> MarketPriceDistribution | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                distribution_type_0 = MarketPriceDistribution.from_dict(data)

                return distribution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketPriceDistribution | None | Unset, data)

        distribution = _parse_distribution(d.pop("distribution", UNSET))

        price_estimation = cls(
            listing_price=listing_price,
            net_price=net_price,
            from_model=from_model,
            evaluated_price=evaluated_price,
            price_range=price_range,
            model_version=model_version,
            sale_probability_30_d=sale_probability_30_d,
            median_days=median_days,
            median_beyond_days=median_beyond_days,
            curve=curve,
            distribution=distribution,
        )

        price_estimation.additional_properties = d
        return price_estimation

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
