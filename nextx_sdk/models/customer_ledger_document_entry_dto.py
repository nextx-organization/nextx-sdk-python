from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CustomerLedgerDocumentEntryDto")



@_attrs_define
class CustomerLedgerDocumentEntryDto:
    

    entry_type: None | str | Unset = UNSET
    """ Loại bút toán """
    ref_code: None | str | Unset = UNSET
    """ Mã chứng từ """
    direction: None | str | Unset = UNSET
    """ Chiều: `DEBIT` tăng nợ, `CREDIT` giảm nợ """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    reason: None | str | Unset = UNSET
    """ Lý do """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    entry_date: datetime.datetime | Unset = UNSET
    """ Ngày bút toán """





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

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        entry_date: str | Unset = UNSET
        if not isinstance(self.entry_date, Unset):
            entry_date = self.entry_date.isoformat()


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
        if reason is not UNSET:
            field_dict["reason"] = reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if entry_date is not UNSET:
            field_dict["entryDate"] = entry_date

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

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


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




        customer_ledger_document_entry_dto = cls(
            entry_type=entry_type,
            ref_code=ref_code,
            direction=direction,
            amount=amount,
            reason=reason,
            notes=notes,
            entry_date=entry_date,
        )

        return customer_ledger_document_entry_dto

