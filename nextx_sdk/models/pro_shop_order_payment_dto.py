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






T = TypeVar("T", bound="ProShopOrderPaymentDto")



@_attrs_define
class ProShopOrderPaymentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    method: None | str | Unset = UNSET
    """ Phương thức """
    amount: int | Unset = UNSET
    """ Số tiền, VND """
    type_: None | str | Unset = UNSET
    """ Loại """
    occurred_on: datetime.date | Unset = UNSET
    """ Ngày thanh toán """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    receipt_code: None | str | Unset = UNSET
    """ Mã phiếu thu """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        method: None | str | Unset
        if isinstance(self.method, Unset):
            method = UNSET
        else:
            method = self.method

        amount = self.amount

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        occurred_on: str | Unset = UNSET
        if not isinstance(self.occurred_on, Unset):
            occurred_on = self.occurred_on.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        receipt_code: None | str | Unset
        if isinstance(self.receipt_code, Unset):
            receipt_code = UNSET
        else:
            receipt_code = self.receipt_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if method is not UNSET:
            field_dict["method"] = method
        if amount is not UNSET:
            field_dict["amount"] = amount
        if type_ is not UNSET:
            field_dict["type"] = type_
        if occurred_on is not UNSET:
            field_dict["occurredOn"] = occurred_on
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if status is not UNSET:
            field_dict["status"] = status
        if receipt_code is not UNSET:
            field_dict["receiptCode"] = receipt_code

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




        def _parse_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        method = _parse_method(d.pop("method", UNSET))


        amount = d.pop("amount", UNSET)

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        _occurred_on = d.pop("occurredOn", UNSET)
        occurred_on: datetime.date | Unset
        if isinstance(_occurred_on,  Unset):
            occurred_on = UNSET
        else:
            occurred_on = datetime.date.fromisoformat(_occurred_on)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_receipt_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_code = _parse_receipt_code(d.pop("receiptCode", UNSET))


        pro_shop_order_payment_dto = cls(
            id=id,
            method=method,
            amount=amount,
            type_=type_,
            occurred_on=occurred_on,
            created_at=created_at,
            created_by_name=created_by_name,
            status=status,
            receipt_code=receipt_code,
        )

        return pro_shop_order_payment_dto

