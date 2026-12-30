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






T = TypeVar("T", bound="RecordOrderPaymentRequest")



@_attrs_define
class RecordOrderPaymentRequest:
    

    amount: float
    """ Số tiền, VND """
    method: None | str
    """ Cách thanh toán """
    collected_at: datetime.datetime
    """ Thời điểm thu tiền """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    bank_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản ngân hàng nhận hoặc chi tiền """





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        method: None | str
        method = self.method

        collected_at = self.collected_at.isoformat()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        bank_account_id: None | str | Unset
        if isinstance(self.bank_account_id, Unset):
            bank_account_id = UNSET
        elif isinstance(self.bank_account_id, UUID):
            bank_account_id = str(self.bank_account_id)
        else:
            bank_account_id = self.bank_account_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "amount": amount,
            "method": method,
            "collectedAt": collected_at,
        })
        if note is not UNSET:
            field_dict["note"] = note
        if bank_account_id is not UNSET:
            field_dict["bankAccountId"] = bank_account_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        def _parse_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        method = _parse_method(d.pop("method"))


        collected_at = datetime.datetime.fromisoformat(d.pop("collectedAt"))




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_bank_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bank_account_id_type_0 = UUID(data)



                return bank_account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bank_account_id = _parse_bank_account_id(d.pop("bankAccountId", UNSET))


        record_order_payment_request = cls(
            amount=amount,
            method=method,
            collected_at=collected_at,
            note=note,
            bank_account_id=bank_account_id,
        )

        return record_order_payment_request

