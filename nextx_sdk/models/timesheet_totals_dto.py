from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TimesheetTotalsDto")



@_attrs_define
class TimesheetTotalsDto:
    

    worked_days: int
    """ Số ngày có đi làm """
    total_minutes: int
    """ Tổng số phút làm việc, `null` khi thiếu giờ ra """
    late_count: int
    """ Số lần đi trễ """
    absent_count: int
    """ Số lần vắng """
    out_of_shift_count: int
    """ Số ngày chấm công ngoài ca """
    early_leave_count: int
    """ Số lần về sớm """





    def to_dict(self) -> dict[str, Any]:
        worked_days = self.worked_days

        total_minutes = self.total_minutes

        late_count = self.late_count

        absent_count = self.absent_count

        out_of_shift_count = self.out_of_shift_count

        early_leave_count = self.early_leave_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "workedDays": worked_days,
            "totalMinutes": total_minutes,
            "lateCount": late_count,
            "absentCount": absent_count,
            "outOfShiftCount": out_of_shift_count,
            "earlyLeaveCount": early_leave_count,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        worked_days = d.pop("workedDays")

        total_minutes = d.pop("totalMinutes")

        late_count = d.pop("lateCount")

        absent_count = d.pop("absentCount")

        out_of_shift_count = d.pop("outOfShiftCount")

        early_leave_count = d.pop("earlyLeaveCount")

        timesheet_totals_dto = cls(
            worked_days=worked_days,
            total_minutes=total_minutes,
            late_count=late_count,
            absent_count=absent_count,
            out_of_shift_count=out_of_shift_count,
            early_leave_count=early_leave_count,
        )

        return timesheet_totals_dto

