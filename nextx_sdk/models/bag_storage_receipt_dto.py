from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="BagStorageReceiptDto")



@_attrs_define
class BagStorageReceiptDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    receipt_code: None | str | Unset = UNSET
    """ Mã phiếu thu """
    receipt_date: datetime.date | Unset = UNSET
    """ Ngày thu """
    amount: int | Unset = UNSET
    """ Số tiền, VND """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    description: None | str | Unset = UNSET
    """ Mô tả """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    has_issued_einvoice: bool | Unset = UNSET
    """ Phiếu đã xuất hoá đơn điện tử chưa """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        receipt_code: None | str | Unset
        if isinstance(self.receipt_code, Unset):
            receipt_code = UNSET
        else:
            receipt_code = self.receipt_code

        receipt_date: str | Unset = UNSET
        if not isinstance(self.receipt_date, Unset):
            receipt_date = self.receipt_date.isoformat()

        amount = self.amount

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        has_issued_einvoice = self.has_issued_einvoice


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if receipt_code is not UNSET:
            field_dict["receiptCode"] = receipt_code
        if receipt_date is not UNSET:
            field_dict["receiptDate"] = receipt_date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if description is not UNSET:
            field_dict["description"] = description
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if has_issued_einvoice is not UNSET:
            field_dict["hasIssuedEinvoice"] = has_issued_einvoice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_receipt_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_code = _parse_receipt_code(d.pop("receiptCode", UNSET))


        _receipt_date = d.pop("receiptDate", UNSET)
        receipt_date: datetime.date | Unset
        if isinstance(_receipt_date,  Unset):
            receipt_date = UNSET
        else:
            receipt_date = datetime.date.fromisoformat(_receipt_date)




        amount = d.pop("amount", UNSET)

        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        has_issued_einvoice = d.pop("hasIssuedEinvoice", UNSET)

        bag_storage_receipt_dto = cls(
            id=id,
            receipt_code=receipt_code,
            receipt_date=receipt_date,
            amount=amount,
            payment_method=payment_method,
            description=description,
            created_at=created_at,
            has_issued_einvoice=has_issued_einvoice,
        )

        return bag_storage_receipt_dto

