from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CustomerLedgerEntryDto")



@_attrs_define
class CustomerLedgerEntryDto:
    

    entry_type: None | str | Unset = UNSET
    """ Loại bút toán """
    ref_code: None | str | Unset = UNSET
    """ Mã chứng từ """
    direction: None | str | Unset = UNSET
    """ Chiều """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    running_balance: float | Unset = UNSET
    """ Số dư luỹ kế, VND """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    entry_date: datetime.datetime | Unset = UNSET
    """ Ngày bút toán """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    receipt_code: None | str | Unset = UNSET
    """ Mã phiếu thu """





    def to_dict(self) -> dict[str, Any]:
        entry_type: None | str | Unset
        if isinstance(self.entry_type, Unset):
            entry_type = UNSET
        else:
            entry_type = self.entry_type

        ref_code: None | str | Unset
        if isinstance(self.ref_code, Unset):
            ref_code = UNSET
        else:
            ref_code = self.ref_code

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        amount = self.amount

        running_balance = self.running_balance

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        entry_date: str | Unset = UNSET
        if not isinstance(self.entry_date, Unset):
            entry_date = self.entry_date.isoformat()

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        receipt_code: None | str | Unset
        if isinstance(self.receipt_code, Unset):
            receipt_code = UNSET
        else:
            receipt_code = self.receipt_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if entry_type is not UNSET:
            field_dict["entryType"] = entry_type
        if ref_code is not UNSET:
            field_dict["refCode"] = ref_code
        if direction is not UNSET:
            field_dict["direction"] = direction
        if amount is not UNSET:
            field_dict["amount"] = amount
        if running_balance is not UNSET:
            field_dict["runningBalance"] = running_balance
        if status is not UNSET:
            field_dict["status"] = status
        if notes is not UNSET:
            field_dict["notes"] = notes
        if entry_date is not UNSET:
            field_dict["entryDate"] = entry_date
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if receipt_code is not UNSET:
            field_dict["receiptCode"] = receipt_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_entry_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        entry_type = _parse_entry_type(d.pop("entryType", UNSET))


        def _parse_ref_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_code = _parse_ref_code(d.pop("refCode", UNSET))


        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        amount = d.pop("amount", UNSET)

        running_balance = d.pop("runningBalance", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _entry_date = d.pop("entryDate", UNSET)
        entry_date: datetime.datetime | Unset
        if isinstance(_entry_date,  Unset):
            entry_date = UNSET
        else:
            entry_date = datetime.datetime.fromisoformat(_entry_date)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_receipt_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_code = _parse_receipt_code(d.pop("receiptCode", UNSET))


        customer_ledger_entry_dto = cls(
            entry_type=entry_type,
            ref_code=ref_code,
            direction=direction,
            amount=amount,
            running_balance=running_balance,
            status=status,
            notes=notes,
            entry_date=entry_date,
            order_code=order_code,
            receipt_code=receipt_code,
        )

        return customer_ledger_entry_dto

