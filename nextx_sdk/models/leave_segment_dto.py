from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="LeaveSegmentDto")



@_attrs_define
class LeaveSegmentDto:
    

    from_date: datetime.date
    """ Từ ngày """
    to_date: datetime.date
    """ Đến ngày """
    leave_symbol: None | str
    """ Ký hiệu nghỉ trên bảng công """
    total_days: float | Unset = UNSET
    """ Tổng số ngày """





    def to_dict(self) -> dict[str, Any]:
        from_date = self.from_date.isoformat()

        to_date = self.to_date.isoformat()

        leave_symbol: None | str
        leave_symbol = self.leave_symbol

        total_days = self.total_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fromDate": from_date,
            "toDate": to_date,
            "leaveSymbol": leave_symbol,
        })
        if total_days is not UNSET:
            field_dict["totalDays"] = total_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_date = datetime.date.fromisoformat(d.pop("fromDate"))




        to_date = datetime.date.fromisoformat(d.pop("toDate"))




        def _parse_leave_symbol(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        leave_symbol = _parse_leave_symbol(d.pop("leaveSymbol"))


        total_days = d.pop("totalDays", UNSET)

        leave_segment_dto = cls(
            from_date=from_date,
            to_date=to_date,
            leave_symbol=leave_symbol,
            total_days=total_days,
        )

        return leave_segment_dto

