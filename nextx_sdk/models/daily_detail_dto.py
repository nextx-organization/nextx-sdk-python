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
  from ..models.daily_shift_detail_dto import DailyShiftDetailDto





T = TypeVar("T", bound="DailyDetailDto")



@_attrs_define
class DailyDetailDto:
    

    date: datetime.date | Unset = UNSET
    """ Ngày """
    assigned_shift: None | str | Unset = UNSET
    """ Ca được xếp """
    symbol: None | str | Unset = UNSET
    """ Ký hiệu """
    clock_in: datetime.datetime | None | Unset = UNSET
    """ Giờ vào """
    clock_out: datetime.datetime | None | Unset = UNSET
    """ Giờ ra """
    worked_hours: float | Unset = UNSET
    """ Số giờ đã làm """
    ot_hours: float | Unset = UNSET
    """ Giờ làm thêm """
    night_shift_hours: float | Unset = UNSET
    """ Giờ làm ca đêm """
    late_minutes: int | Unset = UNSET
    """ Số phút đi trễ """
    early_leave_minutes: int | Unset = UNSET
    """ Số phút về sớm """
    is_workday: bool | Unset = UNSET
    """ Là ngày làm việc """
    is_holiday: bool | Unset = UNSET
    """ Là ngày lễ """
    is_weekly_off: bool | Unset = UNSET
    """ Là ngày nghỉ tuần """
    clock_in_source: None | str | Unset = UNSET
    """ Giờ vào lấy từ đâu """
    clock_out_source: None | str | Unset = UNSET
    """ Giờ ra lấy từ đâu """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    ot_day_hours: float | Unset = UNSET
    """ Giờ làm thêm ban ngày """
    ot_night_hours: float | Unset = UNSET
    """ Giờ làm thêm ban đêm """
    shifts: list[DailyShiftDetailDto] | None | Unset = UNSET
    """ Các ca """





    def to_dict(self) -> dict[str, Any]:
        from ..models.daily_shift_detail_dto import DailyShiftDetailDto # noqa: PLC0415
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        assigned_shift: None | str | Unset
        if isinstance(self.assigned_shift, Unset):
            assigned_shift = UNSET
        else:
            assigned_shift = self.assigned_shift

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        clock_in: None | str | Unset
        if isinstance(self.clock_in, Unset):
            clock_in = UNSET
        elif isinstance(self.clock_in, datetime.datetime):
            clock_in = self.clock_in.isoformat()
        else:
            clock_in = self.clock_in

        clock_out: None | str | Unset
        if isinstance(self.clock_out, Unset):
            clock_out = UNSET
        elif isinstance(self.clock_out, datetime.datetime):
            clock_out = self.clock_out.isoformat()
        else:
            clock_out = self.clock_out

        worked_hours = self.worked_hours

        ot_hours = self.ot_hours

        night_shift_hours = self.night_shift_hours

        late_minutes = self.late_minutes

        early_leave_minutes = self.early_leave_minutes

        is_workday = self.is_workday

        is_holiday = self.is_holiday

        is_weekly_off = self.is_weekly_off

        clock_in_source: None | str | Unset
        if isinstance(self.clock_in_source, Unset):
            clock_in_source = UNSET
        else:
            clock_in_source = self.clock_in_source

        clock_out_source: None | str | Unset
        if isinstance(self.clock_out_source, Unset):
            clock_out_source = UNSET
        else:
            clock_out_source = self.clock_out_source

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        ot_day_hours = self.ot_day_hours

        ot_night_hours = self.ot_night_hours

        shifts: list[dict[str, Any]] | None | Unset
        if isinstance(self.shifts, Unset):
            shifts = UNSET
        elif isinstance(self.shifts, list):
            shifts = []
            for shifts_type_0_item_data in self.shifts:
                shifts_type_0_item = shifts_type_0_item_data.to_dict()
                shifts.append(shifts_type_0_item)


        else:
            shifts = self.shifts


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if assigned_shift is not UNSET:
            field_dict["assignedShift"] = assigned_shift
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if clock_in is not UNSET:
            field_dict["clockIn"] = clock_in
        if clock_out is not UNSET:
            field_dict["clockOut"] = clock_out
        if worked_hours is not UNSET:
            field_dict["workedHours"] = worked_hours
        if ot_hours is not UNSET:
            field_dict["otHours"] = ot_hours
        if night_shift_hours is not UNSET:
            field_dict["nightShiftHours"] = night_shift_hours
        if late_minutes is not UNSET:
            field_dict["lateMinutes"] = late_minutes
        if early_leave_minutes is not UNSET:
            field_dict["earlyLeaveMinutes"] = early_leave_minutes
        if is_workday is not UNSET:
            field_dict["isWorkday"] = is_workday
        if is_holiday is not UNSET:
            field_dict["isHoliday"] = is_holiday
        if is_weekly_off is not UNSET:
            field_dict["isWeeklyOff"] = is_weekly_off
        if clock_in_source is not UNSET:
            field_dict["clockInSource"] = clock_in_source
        if clock_out_source is not UNSET:
            field_dict["clockOutSource"] = clock_out_source
        if note is not UNSET:
            field_dict["note"] = note
        if ot_day_hours is not UNSET:
            field_dict["otDayHours"] = ot_day_hours
        if ot_night_hours is not UNSET:
            field_dict["otNightHours"] = ot_night_hours
        if shifts is not UNSET:
            field_dict["shifts"] = shifts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.daily_shift_detail_dto import DailyShiftDetailDto # noqa: PLC0415
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




        def _parse_assigned_shift(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_shift = _parse_assigned_shift(d.pop("assignedShift", UNSET))


        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        def _parse_clock_in(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                clock_in_type_0 = datetime.datetime.fromisoformat(data)



                return clock_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        clock_in = _parse_clock_in(d.pop("clockIn", UNSET))


        def _parse_clock_out(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                clock_out_type_0 = datetime.datetime.fromisoformat(data)



                return clock_out_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        clock_out = _parse_clock_out(d.pop("clockOut", UNSET))


        worked_hours = d.pop("workedHours", UNSET)

        ot_hours = d.pop("otHours", UNSET)

        night_shift_hours = d.pop("nightShiftHours", UNSET)

        late_minutes = d.pop("lateMinutes", UNSET)

        early_leave_minutes = d.pop("earlyLeaveMinutes", UNSET)

        is_workday = d.pop("isWorkday", UNSET)

        is_holiday = d.pop("isHoliday", UNSET)

        is_weekly_off = d.pop("isWeeklyOff", UNSET)

        def _parse_clock_in_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        clock_in_source = _parse_clock_in_source(d.pop("clockInSource", UNSET))


        def _parse_clock_out_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        clock_out_source = _parse_clock_out_source(d.pop("clockOutSource", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        ot_day_hours = d.pop("otDayHours", UNSET)

        ot_night_hours = d.pop("otNightHours", UNSET)

        def _parse_shifts(data: object) -> list[DailyShiftDetailDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shifts_type_0 = []
                _shifts_type_0 = data
                for shifts_type_0_item_data in (_shifts_type_0):
                    shifts_type_0_item = DailyShiftDetailDto.from_dict(shifts_type_0_item_data)



                    shifts_type_0.append(shifts_type_0_item)

                return shifts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DailyShiftDetailDto] | None | Unset, data)

        shifts = _parse_shifts(d.pop("shifts", UNSET))


        daily_detail_dto = cls(
            date=date,
            assigned_shift=assigned_shift,
            symbol=symbol,
            clock_in=clock_in,
            clock_out=clock_out,
            worked_hours=worked_hours,
            ot_hours=ot_hours,
            night_shift_hours=night_shift_hours,
            late_minutes=late_minutes,
            early_leave_minutes=early_leave_minutes,
            is_workday=is_workday,
            is_holiday=is_holiday,
            is_weekly_off=is_weekly_off,
            clock_in_source=clock_in_source,
            clock_out_source=clock_out_source,
            note=note,
            ot_day_hours=ot_day_hours,
            ot_night_hours=ot_night_hours,
            shifts=shifts,
        )

        return daily_detail_dto

