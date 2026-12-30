from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AttendanceGridTotalsDto")



@_attrs_define
class AttendanceGridTotalsDto:
    

    paid_workdays: float | Unset = UNSET
    """ Số công hưởng lương """
    ot_hours: float | Unset = UNSET
    """ Giờ làm thêm """
    late_minutes: int | Unset = UNSET
    """ Số phút đi trễ """
    absent_days: int | Unset = UNSET
    """ Số ngày vắng """





    def to_dict(self) -> dict[str, Any]:
        paid_workdays = self.paid_workdays

        ot_hours = self.ot_hours

        late_minutes = self.late_minutes

        absent_days = self.absent_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if paid_workdays is not UNSET:
            field_dict["paidWorkdays"] = paid_workdays
        if ot_hours is not UNSET:
            field_dict["otHours"] = ot_hours
        if late_minutes is not UNSET:
            field_dict["lateMinutes"] = late_minutes
        if absent_days is not UNSET:
            field_dict["absentDays"] = absent_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        paid_workdays = d.pop("paidWorkdays", UNSET)

        ot_hours = d.pop("otHours", UNSET)

        late_minutes = d.pop("lateMinutes", UNSET)

        absent_days = d.pop("absentDays", UNSET)

        attendance_grid_totals_dto = cls(
            paid_workdays=paid_workdays,
            ot_hours=ot_hours,
            late_minutes=late_minutes,
            absent_days=absent_days,
        )

        return attendance_grid_totals_dto

