from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DailyShiftDetailDto")



@_attrs_define
class DailyShiftDetailDto:
    

    shift_code: None | str | Unset = UNSET
    """ Mã ca """
    shift_name: None | str | Unset = UNSET
    """ Tên ca """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    clock_in: datetime.datetime | None | Unset = UNSET
    """ Giờ vào """
    clock_out: datetime.datetime | None | Unset = UNSET
    """ Giờ ra """
    late_minutes: int | Unset = UNSET
    """ Số phút đi trễ """
    early_leave_minutes: int | Unset = UNSET
    """ Số phút về sớm """
    worked_hours: float | Unset = UNSET
    """ Số giờ đã làm """





    def to_dict(self) -> dict[str, Any]:
        shift_code: None | str | Unset
        if isinstance(self.shift_code, Unset):
            shift_code = UNSET
        else:
            shift_code = self.shift_code

        shift_name: None | str | Unset
        if isinstance(self.shift_name, Unset):
            shift_name = UNSET
        else:
            shift_name = self.shift_name

        start_time = self.start_time

        end_time = self.end_time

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

        late_minutes = self.late_minutes

        early_leave_minutes = self.early_leave_minutes

        worked_hours = self.worked_hours


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if shift_code is not UNSET:
            field_dict["shiftCode"] = shift_code
        if shift_name is not UNSET:
            field_dict["shiftName"] = shift_name
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if clock_in is not UNSET:
            field_dict["clockIn"] = clock_in
        if clock_out is not UNSET:
            field_dict["clockOut"] = clock_out
        if late_minutes is not UNSET:
            field_dict["lateMinutes"] = late_minutes
        if early_leave_minutes is not UNSET:
            field_dict["earlyLeaveMinutes"] = early_leave_minutes
        if worked_hours is not UNSET:
            field_dict["workedHours"] = worked_hours

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_shift_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shift_code = _parse_shift_code(d.pop("shiftCode", UNSET))


        def _parse_shift_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shift_name = _parse_shift_name(d.pop("shiftName", UNSET))


        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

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


        late_minutes = d.pop("lateMinutes", UNSET)

        early_leave_minutes = d.pop("earlyLeaveMinutes", UNSET)

        worked_hours = d.pop("workedHours", UNSET)

        daily_shift_detail_dto = cls(
            shift_code=shift_code,
            shift_name=shift_name,
            start_time=start_time,
            end_time=end_time,
            clock_in=clock_in,
            clock_out=clock_out,
            late_minutes=late_minutes,
            early_leave_minutes=early_leave_minutes,
            worked_hours=worked_hours,
        )

        return daily_shift_detail_dto

