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






T = TypeVar("T", bound="LoyaltyLedgerEntryDto")



@_attrs_define
class LoyaltyLedgerEntryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    entry_type: None | str | Unset = UNSET
    """ Loại bút toán """
    points: int | Unset = UNSET
    """ Số điểm """
    balance_after: int | Unset = UNSET
    """ Số dư sau giao dịch, VND """
    ref_code: None | str | Unset = UNSET
    """ Mã chứng từ """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    occurred_at: datetime.datetime | Unset = UNSET
    """ Thời điểm xảy ra """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        entry_type: None | str | Unset
        if isinstance(self.entry_type, Unset):
            entry_type = UNSET
        else:
            entry_type = self.entry_type

        points = self.points

        balance_after = self.balance_after

        ref_code: None | str | Unset
        if isinstance(self.ref_code, Unset):
            ref_code = UNSET
        else:
            ref_code = self.ref_code

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if entry_type is not UNSET:
            field_dict["entryType"] = entry_type
        if points is not UNSET:
            field_dict["points"] = points
        if balance_after is not UNSET:
            field_dict["balanceAfter"] = balance_after
        if ref_code is not UNSET:
            field_dict["refCode"] = ref_code
        if note is not UNSET:
            field_dict["note"] = note
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at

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




        def _parse_entry_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        entry_type = _parse_entry_type(d.pop("entryType", UNSET))


        points = d.pop("points", UNSET)

        balance_after = d.pop("balanceAfter", UNSET)

        def _parse_ref_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_code = _parse_ref_code(d.pop("refCode", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        _occurred_at = d.pop("occurredAt", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at,  Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)




        loyalty_ledger_entry_dto = cls(
            id=id,
            entry_type=entry_type,
            points=points,
            balance_after=balance_after,
            ref_code=ref_code,
            note=note,
            occurred_at=occurred_at,
        )

        return loyalty_ledger_entry_dto

