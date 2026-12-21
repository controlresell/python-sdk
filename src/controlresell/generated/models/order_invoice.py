from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="OrderInvoice")


@_attrs_define
class OrderInvoice:
    """
    Attributes:
        id (UUID):
        number (str):
        order_id (UUID):
        status (str):
        issue_date (datetime.datetime):
        total (Money):
        pdf_url (None | str | Unset):
    """

    id: UUID
    number: str
    order_id: UUID
    status: str
    issue_date: datetime.datetime
    total: Money
    pdf_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        number = self.number

        order_id = str(self.order_id)

        status = self.status

        issue_date = self.issue_date.isoformat()

        total = self.total.to_dict()

        pdf_url: None | str | Unset
        if isinstance(self.pdf_url, Unset):
            pdf_url = UNSET
        else:
            pdf_url = self.pdf_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "number": number,
                "orderId": order_id,
                "status": status,
                "issueDate": issue_date,
                "total": total,
            }
        )
        if pdf_url is not UNSET:
            field_dict["pdfUrl"] = pdf_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        number = d.pop("number")

        order_id = UUID(d.pop("orderId"))

        status = d.pop("status")

        issue_date = datetime.datetime.fromisoformat(d.pop("issueDate"))

        total = Money.from_dict(d.pop("total"))

        def _parse_pdf_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdf_url = _parse_pdf_url(d.pop("pdfUrl", UNSET))

        order_invoice = cls(
            id=id,
            number=number,
            order_id=order_id,
            status=status,
            issue_date=issue_date,
            total=total,
            pdf_url=pdf_url,
        )

        order_invoice.additional_properties = d
        return order_invoice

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
