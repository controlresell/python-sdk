from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.count_range import CountRange
    from ..models.date_range import DateRange
    from ..models.money_range import MoneyRange
    from ..models.time_range import TimeRange


T = TypeVar("T", bound="SavedFilterCriteria")


@_attrs_define
class SavedFilterCriteria:
    """
    Attributes:
        account_ids (list[UUID] | None | Unset):
        platforms (list[str] | None | Unset):
        transaction_type (None | str | Unset):
        category_ids (list[int] | None | Unset):
        brand_ids (list[int] | None | Unset):
        size_ids (list[int] | None | Unset):
        label_ids (list[int] | None | Unset):
        estimated_price (MoneyRange | None | Unset):
        favorites_count (CountRange | None | Unset):
        views_count (CountRange | None | Unset):
        purchase_date (DateRange | None | Unset):
        selling_date (DateRange | None | Unset):
        time_ranges (list[TimeRange] | None | Unset):
    """

    account_ids: list[UUID] | None | Unset = UNSET
    platforms: list[str] | None | Unset = UNSET
    transaction_type: None | str | Unset = UNSET
    category_ids: list[int] | None | Unset = UNSET
    brand_ids: list[int] | None | Unset = UNSET
    size_ids: list[int] | None | Unset = UNSET
    label_ids: list[int] | None | Unset = UNSET
    estimated_price: MoneyRange | None | Unset = UNSET
    favorites_count: CountRange | None | Unset = UNSET
    views_count: CountRange | None | Unset = UNSET
    purchase_date: DateRange | None | Unset = UNSET
    selling_date: DateRange | None | Unset = UNSET
    time_ranges: list[TimeRange] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.count_range import CountRange
        from ..models.date_range import DateRange
        from ..models.money_range import MoneyRange

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = []
            for account_ids_type_0_item_data in self.account_ids:
                account_ids_type_0_item = str(account_ids_type_0_item_data)
                account_ids.append(account_ids_type_0_item)

        else:
            account_ids = self.account_ids

        platforms: list[str] | None | Unset
        if isinstance(self.platforms, Unset):
            platforms = UNSET
        elif isinstance(self.platforms, list):
            platforms = self.platforms

        else:
            platforms = self.platforms

        transaction_type: None | str | Unset
        if isinstance(self.transaction_type, Unset):
            transaction_type = UNSET
        else:
            transaction_type = self.transaction_type

        category_ids: list[int] | None | Unset
        if isinstance(self.category_ids, Unset):
            category_ids = UNSET
        elif isinstance(self.category_ids, list):
            category_ids = self.category_ids

        else:
            category_ids = self.category_ids

        brand_ids: list[int] | None | Unset
        if isinstance(self.brand_ids, Unset):
            brand_ids = UNSET
        elif isinstance(self.brand_ids, list):
            brand_ids = self.brand_ids

        else:
            brand_ids = self.brand_ids

        size_ids: list[int] | None | Unset
        if isinstance(self.size_ids, Unset):
            size_ids = UNSET
        elif isinstance(self.size_ids, list):
            size_ids = self.size_ids

        else:
            size_ids = self.size_ids

        label_ids: list[int] | None | Unset
        if isinstance(self.label_ids, Unset):
            label_ids = UNSET
        elif isinstance(self.label_ids, list):
            label_ids = self.label_ids

        else:
            label_ids = self.label_ids

        estimated_price: dict[str, Any] | None | Unset
        if isinstance(self.estimated_price, Unset):
            estimated_price = UNSET
        elif isinstance(self.estimated_price, MoneyRange):
            estimated_price = self.estimated_price.to_dict()
        else:
            estimated_price = self.estimated_price

        favorites_count: dict[str, Any] | None | Unset
        if isinstance(self.favorites_count, Unset):
            favorites_count = UNSET
        elif isinstance(self.favorites_count, CountRange):
            favorites_count = self.favorites_count.to_dict()
        else:
            favorites_count = self.favorites_count

        views_count: dict[str, Any] | None | Unset
        if isinstance(self.views_count, Unset):
            views_count = UNSET
        elif isinstance(self.views_count, CountRange):
            views_count = self.views_count.to_dict()
        else:
            views_count = self.views_count

        purchase_date: dict[str, Any] | None | Unset
        if isinstance(self.purchase_date, Unset):
            purchase_date = UNSET
        elif isinstance(self.purchase_date, DateRange):
            purchase_date = self.purchase_date.to_dict()
        else:
            purchase_date = self.purchase_date

        selling_date: dict[str, Any] | None | Unset
        if isinstance(self.selling_date, Unset):
            selling_date = UNSET
        elif isinstance(self.selling_date, DateRange):
            selling_date = self.selling_date.to_dict()
        else:
            selling_date = self.selling_date

        time_ranges: list[dict[str, Any]] | None | Unset
        if isinstance(self.time_ranges, Unset):
            time_ranges = UNSET
        elif isinstance(self.time_ranges, list):
            time_ranges = []
            for time_ranges_type_0_item_data in self.time_ranges:
                time_ranges_type_0_item = time_ranges_type_0_item_data.to_dict()
                time_ranges.append(time_ranges_type_0_item)

        else:
            time_ranges = self.time_ranges

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids
        if platforms is not UNSET:
            field_dict["platforms"] = platforms
        if transaction_type is not UNSET:
            field_dict["transactionType"] = transaction_type
        if category_ids is not UNSET:
            field_dict["categoryIds"] = category_ids
        if brand_ids is not UNSET:
            field_dict["brandIds"] = brand_ids
        if size_ids is not UNSET:
            field_dict["sizeIds"] = size_ids
        if label_ids is not UNSET:
            field_dict["labelIds"] = label_ids
        if estimated_price is not UNSET:
            field_dict["estimatedPrice"] = estimated_price
        if favorites_count is not UNSET:
            field_dict["favoritesCount"] = favorites_count
        if views_count is not UNSET:
            field_dict["viewsCount"] = views_count
        if purchase_date is not UNSET:
            field_dict["purchaseDate"] = purchase_date
        if selling_date is not UNSET:
            field_dict["sellingDate"] = selling_date
        if time_ranges is not UNSET:
            field_dict["timeRanges"] = time_ranges

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.count_range import CountRange
        from ..models.date_range import DateRange
        from ..models.money_range import MoneyRange
        from ..models.time_range import TimeRange

        d = dict(src_dict)

        def _parse_account_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = []
                _account_ids_type_0 = data
                for account_ids_type_0_item_data in _account_ids_type_0:
                    account_ids_type_0_item = UUID(account_ids_type_0_item_data)

                    account_ids_type_0.append(account_ids_type_0_item)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("accountIds", UNSET))

        def _parse_platforms(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                platforms_type_0 = cast(list[str], data)

                return platforms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        platforms = _parse_platforms(d.pop("platforms", UNSET))

        def _parse_transaction_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transaction_type = _parse_transaction_type(d.pop("transactionType", UNSET))

        def _parse_category_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                category_ids_type_0 = cast(list[int], data)

                return category_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        category_ids = _parse_category_ids(d.pop("categoryIds", UNSET))

        def _parse_brand_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                brand_ids_type_0 = cast(list[int], data)

                return brand_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        brand_ids = _parse_brand_ids(d.pop("brandIds", UNSET))

        def _parse_size_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                size_ids_type_0 = cast(list[int], data)

                return size_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        size_ids = _parse_size_ids(d.pop("sizeIds", UNSET))

        def _parse_label_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_ids_type_0 = cast(list[int], data)

                return label_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        label_ids = _parse_label_ids(d.pop("labelIds", UNSET))

        def _parse_estimated_price(data: object) -> MoneyRange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimated_price_type_0 = MoneyRange.from_dict(data)

                return estimated_price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MoneyRange | None | Unset, data)

        estimated_price = _parse_estimated_price(d.pop("estimatedPrice", UNSET))

        def _parse_favorites_count(data: object) -> CountRange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                favorites_count_type_0 = CountRange.from_dict(data)

                return favorites_count_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CountRange | None | Unset, data)

        favorites_count = _parse_favorites_count(d.pop("favoritesCount", UNSET))

        def _parse_views_count(data: object) -> CountRange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                views_count_type_0 = CountRange.from_dict(data)

                return views_count_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CountRange | None | Unset, data)

        views_count = _parse_views_count(d.pop("viewsCount", UNSET))

        def _parse_purchase_date(data: object) -> DateRange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                purchase_date_type_0 = DateRange.from_dict(data)

                return purchase_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DateRange | None | Unset, data)

        purchase_date = _parse_purchase_date(d.pop("purchaseDate", UNSET))

        def _parse_selling_date(data: object) -> DateRange | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                selling_date_type_0 = DateRange.from_dict(data)

                return selling_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DateRange | None | Unset, data)

        selling_date = _parse_selling_date(d.pop("sellingDate", UNSET))

        def _parse_time_ranges(data: object) -> list[TimeRange] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_ranges_type_0 = []
                _time_ranges_type_0 = data
                for time_ranges_type_0_item_data in _time_ranges_type_0:
                    time_ranges_type_0_item = TimeRange.from_dict(
                        time_ranges_type_0_item_data
                    )

                    time_ranges_type_0.append(time_ranges_type_0_item)

                return time_ranges_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TimeRange] | None | Unset, data)

        time_ranges = _parse_time_ranges(d.pop("timeRanges", UNSET))

        saved_filter_criteria = cls(
            account_ids=account_ids,
            platforms=platforms,
            transaction_type=transaction_type,
            category_ids=category_ids,
            brand_ids=brand_ids,
            size_ids=size_ids,
            label_ids=label_ids,
            estimated_price=estimated_price,
            favorites_count=favorites_count,
            views_count=views_count,
            purchase_date=purchase_date,
            selling_date=selling_date,
            time_ranges=time_ranges,
        )

        saved_filter_criteria.additional_properties = d
        return saved_filter_criteria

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
