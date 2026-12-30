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






T = TypeVar("T", bound="CreateAttendanceRawResult")



@_attrs_define
class CreateAttendanceRawResult:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    date: datetime.date | Unset = UNSET
    """ Ngày """
    resolved_symbol: None | str | Unset = UNSET
    """ Ký hiệu công đã tính """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        resolved_symbol: None | str | Unset
        if isinstance(self.resolved_symbol, Unset):
            resolved_symbol = UNSET
        else:
            resolved_symbol = self.resolved_symbol


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if date is not UNSET:
            field_dict["date"] = date
        if resolved_symbol is not UNSET:
            field_dict["resolvedSymbol"] = resolved_symbol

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




        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




        def _parse_resolved_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolved_symbol = _parse_resolved_symbol(d.pop("resolvedSymbol", UNSET))


        create_attendance_raw_result = cls(
            id=id,
            date=date,
            resolved_symbol=resolved_symbol,
        )

        return create_attendance_raw_result

