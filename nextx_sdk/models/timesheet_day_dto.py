from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.timesheet_shift_dto import TimesheetShiftDto





T = TypeVar("T", bound="TimesheetDayDto")



@_attrs_define
class TimesheetDayDto:
    

    date: datetime.date
    """ Ngày """
    status: None | str
    """ Trạng thái """
    scan_count: int
    """ Số lượt quét """
    late_minutes: int
    """ Số phút đi trễ """
    shifts: list[TimesheetShiftDto] | None
    """ Các ca """
    early_leave_minutes: int
    """ Số phút về sớm """
    first_in: datetime.datetime | None | Unset = UNSET
    """ Lượt vào đầu tiên """
    last_out: datetime.datetime | None | Unset = UNSET
    """ Lượt ra cuối cùng """
    total_minutes: int | None | Unset = UNSET
    """ Tổng số phút làm việc, `null` khi thiếu giờ ra """





    def to_dict(self) -> dict[str, Any]:
        from ..models.timesheet_shift_dto import TimesheetShiftDto # noqa: PLC0415
        date = self.date.isoformat()

        status: None | str
        status = self.status

        scan_count = self.scan_count

        late_minutes = self.late_minutes

        shifts: list[dict[str, Any]] | None
        if isinstance(self.shifts, list):
            shifts = []
            for shifts_type_0_item_data in self.shifts:
                shifts_type_0_item = shifts_type_0_item_data.to_dict()
                shifts.append(shifts_type_0_item)


        else:
            shifts = self.shifts

        early_leave_minutes = self.early_leave_minutes

        first_in: None | str | Unset
        if isinstance(self.first_in, Unset):
            first_in = UNSET
        elif isinstance(self.first_in, datetime.datetime):
            first_in = self.first_in.isoformat()
        else:
            first_in = self.first_in

        last_out: None | str | Unset
        if isinstance(self.last_out, Unset):
            last_out = UNSET
        elif isinstance(self.last_out, datetime.datetime):
            last_out = self.last_out.isoformat()
        else:
            last_out = self.last_out

        total_minutes: int | None | Unset
        if isinstance(self.total_minutes, Unset):
            total_minutes = UNSET
        else:
            total_minutes = self.total_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "date": date,
            "status": status,
            "scanCount": scan_count,
            "lateMinutes": late_minutes,
            "shifts": shifts,
            "earlyLeaveMinutes": early_leave_minutes,
        })
        if first_in is not UNSET:
            field_dict["firstIn"] = first_in
        if last_out is not UNSET:
            field_dict["lastOut"] = last_out
        if total_minutes is not UNSET:
            field_dict["totalMinutes"] = total_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.timesheet_shift_dto import TimesheetShiftDto # noqa: PLC0415
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))




        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        scan_count = d.pop("scanCount")

        late_minutes = d.pop("lateMinutes")

        def _parse_shifts(data: object) -> list[TimesheetShiftDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shifts_type_0 = []
                _shifts_type_0 = data
                for shifts_type_0_item_data in (_shifts_type_0):
                    shifts_type_0_item = TimesheetShiftDto.from_dict(shifts_type_0_item_data)



                    shifts_type_0.append(shifts_type_0_item)

                return shifts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TimesheetShiftDto] | None, data)

        shifts = _parse_shifts(d.pop("shifts"))


        early_leave_minutes = d.pop("earlyLeaveMinutes")

        def _parse_first_in(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_in_type_0 = datetime.datetime.fromisoformat(data)



                return first_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_in = _parse_first_in(d.pop("firstIn", UNSET))


        def _parse_last_out(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_out_type_0 = datetime.datetime.fromisoformat(data)



                return last_out_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_out = _parse_last_out(d.pop("lastOut", UNSET))


        def _parse_total_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_minutes = _parse_total_minutes(d.pop("totalMinutes", UNSET))


        timesheet_day_dto = cls(
            date=date,
            status=status,
            scan_count=scan_count,
            late_minutes=late_minutes,
            shifts=shifts,
            early_leave_minutes=early_leave_minutes,
            first_in=first_in,
            last_out=last_out,
            total_minutes=total_minutes,
        )

        return timesheet_day_dto

