from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_shift_request_attendance_mode import check_create_shift_request_attendance_mode
from ..models.create_shift_request_attendance_mode import CreateShiftRequestAttendanceMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateShiftRequest")



@_attrs_define
class CreateShiftRequest:
    

    code: None | str
    """ Mã """
    name: None | str
    """ Tên """
    name_en: None | str | Unset = UNSET
    """ Tên tiếng Anh """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    break_minutes: int | Unset = UNSET
    """ Số phút nghỉ giữa giờ """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    night_window_start: None | str | Unset = UNSET
    """ Giờ bắt đầu tính làm đêm """
    night_window_end: None | str | Unset = UNSET
    """ Giờ kết thúc tính làm đêm """
    attendance_mode: CreateShiftRequestAttendanceMode | Unset = UNSET
    """ Kiểu chấm công: `FIXED` theo giờ ca, `FLEXIBLE` theo lần chấm đầu và cuối """
    late_grace_minutes: int | None | Unset = UNSET
    """ Số phút đi muộn được bỏ qua """
    early_leave_grace_minutes: int | None | Unset = UNSET
    """ Số phút về sớm được bỏ qua """





    def to_dict(self) -> dict[str, Any]:
        code: None | str
        code = self.code

        name: None | str
        name = self.name

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en

        start_time = self.start_time

        end_time = self.end_time

        break_minutes = self.break_minutes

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
            "code": code,
            "name": name,
        })
        if name_en is not UNSET:
            field_dict["nameEn"] = name_en
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if break_minutes is not UNSET:
            field_dict["breakMinutes"] = break_minutes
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
        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("nameEn", UNSET))


        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        break_minutes = d.pop("breakMinutes", UNSET)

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
        attendance_mode: CreateShiftRequestAttendanceMode | Unset
        if isinstance(_attendance_mode,  Unset):
            attendance_mode = UNSET
        else:
            attendance_mode = check_create_shift_request_attendance_mode(_attendance_mode)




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


        create_shift_request = cls(
            code=code,
            name=name,
            name_en=name_en,
            start_time=start_time,
            end_time=end_time,
            break_minutes=break_minutes,
            is_active=is_active,
            night_window_start=night_window_start,
            night_window_end=night_window_end,
            attendance_mode=attendance_mode,
            late_grace_minutes=late_grace_minutes,
            early_leave_grace_minutes=early_leave_grace_minutes,
        )

        return create_shift_request

