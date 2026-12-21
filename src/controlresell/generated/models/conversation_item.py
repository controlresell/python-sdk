from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ConversationItem")


@_attrs_define
class ConversationItem:
    """
    Attributes:
        id (int):
        name (str):
        sold (bool):
        transaction_ids (list[UUID]):
        sku (None | str | Unset):
        link (None | str | Unset):
        listing_id (None | Unset | UUID):
        price (Money | None | Unset):
    """

    id: int
    name: str
    sold: bool
    transaction_ids: list[UUID]
    sku: None | str | Unset = UNSET
    link: None | str | Unset = UNSET
    listing_id: None | Unset | UUID = UNSET
    price: Money | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        id = self.id

        name = self.name

        sold = self.sold

        transaction_ids = []
        for transaction_ids_item_data in self.transaction_ids:
            transaction_ids_item = str(transaction_ids_item_data)
            transaction_ids.append(transaction_ids_item)

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        link: None | str | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        else:
            link = self.link

        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        elif isinstance(self.listing_id, UUID):
            listing_id = str(self.listing_id)
        else:
            listing_id = self.listing_id

        price: dict[str, Any] | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        elif isinstance(self.price, Money):
            price = self.price.to_dict()
        else:
            price = self.price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "sold": sold,
                "transactionIds": transaction_ids,
            }
        )
        if sku is not UNSET:
            field_dict["sku"] = sku
        if link is not UNSET:
            field_dict["link"] = link
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if price is not UNSET:
            field_dict["price"] = price

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        sold = d.pop("sold")

        transaction_ids = []
        _transaction_ids = d.pop("transactionIds")
        for transaction_ids_item_data in _transaction_ids:
            transaction_ids_item = UUID(transaction_ids_item_data)

            transaction_ids.append(transaction_ids_item)

        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))

        def _parse_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link = _parse_link(d.pop("link", UNSET))

        def _parse_listing_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                listing_id_type_0 = UUID(data)

                return listing_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))

        def _parse_price(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_type_0 = Money.from_dict(data)

                return price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        conversation_item = cls(
            id=id,
            name=name,
            sold=sold,
            transaction_ids=transaction_ids,
            sku=sku,
            link=link,
            listing_id=listing_id,
            price=price,
        )

        conversation_item.additional_properties = d
        return conversation_item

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
