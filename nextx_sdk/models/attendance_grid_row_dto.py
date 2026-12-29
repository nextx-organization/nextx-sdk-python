from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.attendance_grid_row_dto_days_type_0 import AttendanceGridRowDtoDaysType0





T = TypeVar("T", bound="AttendanceGridRowDto")



@_attrs_define
class AttendanceGridRowDto:
    

    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    user_id: None | Unset | UUID = UNSET
    """ Id tài khoản """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    org_unit_name: None | str | Unset = UNSET
    """ Tên phòng ban """
    position_name: None | str | Unset = UNSET
    """ Tên chức vụ """
    days: AttendanceGridRowDtoDaysType0 | None | Unset = UNSET
    """ Số ngày """
    paid_workdays: float | Unset = UNSET
    """ Số công hưởng lương """
    ot_hours: float | Unset = UNSET
    """ Giờ làm thêm """
    late_minutes: int | Unset = UNSET
    """ Số phút đi trễ """
    late_count: int | Unset = UNSET
    """ Số lần đi trễ """
    absent_days: int | Unset = UNSET
    """ Số ngày vắng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attendance_grid_row_dto_days_type_0 import AttendanceGridRowDtoDaysType0 # noqa: PLC0415
        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        elif isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        employee_code: None | str | Unset
        if isinstance(self.employee_code, Unset):
            employee_code = UNSET
        else:
            employee_code = self.employee_code

        employee_name: None | str | Unset
        if isinstance(self.employee_name, Unset):
            employee_name = UNSET
        else:
            employee_name = self.employee_name

        org_unit_name: None | str | Unset
        if isinstance(self.org_unit_name, Unset):
            org_unit_name = UNSET
        else:
            org_unit_name = self.org_unit_name

        position_name: None | str | Unset
        if isinstance(self.position_name, Unset):
            position_name = UNSET
        else:
            position_name = self.position_name

        days: dict[str, Any] | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        elif isinstance(self.days, AttendanceGridRowDtoDaysType0):
            days = self.days.to_dict()
        else:
            days = self.days

        paid_workdays = self.paid_workdays

        ot_hours = self.ot_hours

        late_minutes = self.late_minutes

        late_count = self.late_count

        absent_days = self.absent_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if org_unit_name is not UNSET:
            field_dict["orgUnitName"] = org_unit_name
        if position_name is not UNSET:
            field_dict["positionName"] = position_name
        if days is not UNSET:
            field_dict["days"] = days
        if paid_workdays is not UNSET:
            field_dict["paidWorkdays"] = paid_workdays
        if ot_hours is not UNSET:
            field_dict["otHours"] = ot_hours
        if late_minutes is not UNSET:
            field_dict["lateMinutes"] = late_minutes
        if late_count is not UNSET:
            field_dict["lateCount"] = late_count
        if absent_days is not UNSET:
            field_dict["absentDays"] = absent_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attendance_grid_row_dto_days_type_0 import AttendanceGridRowDtoDaysType0 # noqa: PLC0415
        d = dict(src_dict)
        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_id_type_0 = UUID(data)



                return user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        user_id = _parse_user_id(d.pop("userId", UNSET))


        def _parse_employee_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_code = _parse_employee_code(d.pop("employeeCode", UNSET))


        def _parse_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_name = _parse_employee_name(d.pop("employeeName", UNSET))


        def _parse_org_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org_unit_name = _parse_org_unit_name(d.pop("orgUnitName", UNSET))


        def _parse_position_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        position_name = _parse_position_name(d.pop("positionName", UNSET))


        def _parse_days(data: object) -> AttendanceGridRowDtoDaysType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                days_type_0 = AttendanceGridRowDtoDaysType0.from_dict(data)



                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AttendanceGridRowDtoDaysType0 | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))


        paid_workdays = d.pop("paidWorkdays", UNSET)

        ot_hours = d.pop("otHours", UNSET)

        late_minutes = d.pop("lateMinutes", UNSET)

        late_count = d.pop("lateCount", UNSET)

        absent_days = d.pop("absentDays", UNSET)

        attendance_grid_row_dto = cls(
            employee_id=employee_id,
            user_id=user_id,
            employee_code=employee_code,
            employee_name=employee_name,
            org_unit_name=org_unit_name,
            position_name=position_name,
            days=days,
            paid_workdays=paid_workdays,
            ot_hours=ot_hours,
            late_minutes=late_minutes,
            late_count=late_count,
            absent_days=absent_days,
        )

        return attendance_grid_row_dto

