from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.shift_dto_attendance_mode import check_shift_dto_attendance_mode
from ..models.shift_dto_attendance_mode import ShiftDtoAttendanceMode
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ShiftDto")



@_attrs_define
class ShiftDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    name_en: None | str | Unset = UNSET
    """ Tên tiếng Anh """
    start_time: None | str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: None | str | Unset = UNSET
    """ Giờ kết thúc """
    is_overnight: bool | Unset = UNSET
    """ Ca qua đêm """
    overtime_mark: None | str | Unset = UNSET
    """ Ký hiệu tăng ca """
    break_minutes: int | Unset = UNSET
    """ Số phút nghỉ giữa giờ """
    working_hours: float | Unset = UNSET
    """ Số giờ công """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    night_window_start: None | str | Unset = UNSET
    """ Giờ bắt đầu tính làm đêm """
    night_window_end: None | str | Unset = UNSET
    """ Giờ kết thúc tính làm đêm """
    attendance_mode: ShiftDtoAttendanceMode | Unset = UNSET
    """ Kiểu chấm công: `FIXED` theo giờ ca, `FLEXIBLE` theo lần chấm đầu và cuối """
    late_grace_minutes: int | None | Unset = UNSET
    """ Số phút đi muộn được bỏ qua """
    early_leave_grace_minutes: int | None | Unset = UNSET
    """ Số phút về sớm được bỏ qua """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        is_overnight = self.is_overnight

        overtime_mark: None | str | Unset
        if isinstance(self.overtime_mark, Unset):
            overtime_mark = UNSET
        else:
            overtime_mark = self.overtime_mark

        break_minutes = self.break_minutes

        working_hours = self.working_hours

        is_active = self.is_active

        night_window_start: None | str | Unset
        if isinstance(self.night_window_start, Unset):
            night_window_start = UNSET
        else:
            night_window_start = self.night_window_start

        night_window_end: None | str | Unset
        if isinstance(self.night_window_end, Unset):
            night_window_end = UNSET
        else:
            night_window_end = self.night_window_end

        attendance_mode: str | Unset = UNSET
        if not isinstance(self.attendance_mode, Unset):
            attendance_mode = self.attendance_mode


        late_grace_minutes: int | None | Unset
        if isinstance(self.late_grace_minutes, Unset):
            late_grace_minutes = UNSET
        else:
            late_grace_minutes = self.late_grace_minutes

        early_leave_grace_minutes: int | None | Unset
        if isinstance(self.early_leave_grace_minutes, Unset):
            early_leave_grace_minutes = UNSET
        else:
            early_leave_grace_minutes = self.early_leave_grace_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if name_en is not UNSET:
            field_dict["nameEn"] = name_en
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if is_overnight is not UNSET:
            field_dict["isOvernight"] = is_overnight
        if overtime_mark is not UNSET:
            field_dict["overtimeMark"] = overtime_mark
        if break_minutes is not UNSET:
            field_dict["breakMinutes"] = break_minutes
        if working_hours is not UNSET:
            field_dict["workingHours"] = working_hours
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if night_window_start is not UNSET:
            field_dict["nightWindowStart"] = night_window_start
        if night_window_end is not UNSET:
            field_dict["nightWindowEnd"] = night_window_end
        if attendance_mode is not UNSET:
            field_dict["attendanceMode"] = attendance_mode
        if late_grace_minutes is not UNSET:
            field_dict["lateGraceMinutes"] = late_grace_minutes
        if early_leave_grace_minutes is not UNSET:
            field_dict["earlyLeaveGraceMinutes"] = early_leave_grace_minutes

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("nameEn", UNSET))


        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))


        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))


        is_overnight = d.pop("isOvernight", UNSET)

        def _parse_overtime_mark(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overtime_mark = _parse_overtime_mark(d.pop("overtimeMark", UNSET))


        break_minutes = d.pop("breakMinutes", UNSET)

        working_hours = d.pop("workingHours", UNSET)

        is_active = d.pop("isActive", UNSET)

        def _parse_night_window_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        night_window_start = _parse_night_window_start(d.pop("nightWindowStart", UNSET))


        def _parse_night_window_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        night_window_end = _parse_night_window_end(d.pop("nightWindowEnd", UNSET))


        _attendance_mode = d.pop("attendanceMode", UNSET)
        attendance_mode: ShiftDtoAttendanceMode | Unset
        if isinstance(_attendance_mode,  Unset):
            attendance_mode = UNSET
        else:
            attendance_mode = check_shift_dto_attendance_mode(_attendance_mode)




        def _parse_late_grace_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        late_grace_minutes = _parse_late_grace_minutes(d.pop("lateGraceMinutes", UNSET))


        def _parse_early_leave_grace_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        early_leave_grace_minutes = _parse_early_leave_grace_minutes(d.pop("earlyLeaveGraceMinutes", UNSET))


        shift_dto = cls(
            id=id,
            code=code,
            name=name,
            name_en=name_en,
            start_time=start_time,
            end_time=end_time,
            is_overnight=is_overnight,
            overtime_mark=overtime_mark,
            break_minutes=break_minutes,
            working_hours=working_hours,
            is_active=is_active,
            night_window_start=night_window_start,
            night_window_end=night_window_end,
            attendance_mode=attendance_mode,
            late_grace_minutes=late_grace_minutes,
            early_leave_grace_minutes=early_leave_grace_minutes,
        )

        return shift_dto

