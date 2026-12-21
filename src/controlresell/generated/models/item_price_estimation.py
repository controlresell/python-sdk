from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price_estimation import PriceEstimation


T = TypeVar("T", bound="ItemPriceEstimation")


@_attrs_define
class ItemPriceEstimation:
    """
    Attributes:
        item_id (int):
        estimation (None | PriceEstimation | Unset):
    """

    item_id: int
    estimation: None | PriceEstimation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.price_estimation import PriceEstimation

        item_id = self.item_id

        estimation: dict[str, Any] | None | Unset
        if isinstance(self.estimation, Unset):
            estimation = UNSET
        elif isinstance(self.estimation, PriceEstimation):
            estimation = self.estimation.to_dict()
        else:
            estimation = self.estimation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "itemId": item_id,
            }
        )
        if estimation is not UNSET:
            field_dict["estimation"] = estimation

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.price_estimation import PriceEstimation

        d = dict(src_dict)
        item_id = d.pop("itemId")

        def _parse_estimation(data: object) -> None | PriceEstimation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimation_type_0 = PriceEstimation.from_dict(data)

                return estimation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PriceEstimation | Unset, data)

        estimation = _parse_estimation(d.pop("estimation", UNSET))

        item_price_estimation = cls(
            item_id=item_id,
            estimation=estimation,
        )

        item_price_estimation.additional_properties = d
        return item_price_estimation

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
