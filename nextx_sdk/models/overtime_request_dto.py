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






T = TypeVar("T", bound="OvertimeRequestDto")



@_attrs_define
class OvertimeRequestDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_full_name: None | str | Unset = UNSET
    """ Họ tên nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    work_date: datetime.date | Unset = UNSET
    """ Ngày làm """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    total_hours: float | Unset = UNSET
    """ Tổng số giờ """
    break_minutes: int | Unset = UNSET
    """ Số phút nghỉ giữa giờ """
    reason: None | str | Unset = UNSET
    """ Lý do """
    project_or_task: None | str | Unset = UNSET
    """ Dự án hoặc công việc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    rejection_reason: None | str | Unset = UNSET
    """ Lý do từ chối """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """
    decided_at: datetime.datetime | None | Unset = UNSET
    """ Quyết định lúc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        employee_full_name: None | str | Unset
        if isinstance(self.employee_full_name, Unset):
            employee_full_name = UNSET
        else:
            employee_full_name = self.employee_full_name

        employee_code: None | str | Unset
        if isinstance(self.employee_code, Unset):
            employee_code = UNSET
        else:
            employee_code = self.employee_code

        work_date: str | Unset = UNSET
        if not isinstance(self.work_date, Unset):
            work_date = self.work_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        total_hours = self.total_hours

        break_minutes = self.break_minutes

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        project_or_task: None | str | Unset
        if isinstance(self.project_or_task, Unset):
            project_or_task = UNSET
        else:
            project_or_task = self.project_or_task

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        rejection_reason: None | str | Unset
        if isinstance(self.rejection_reason, Unset):
            rejection_reason = UNSET
        else:
            rejection_reason = self.rejection_reason

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_full_name is not UNSET:
            field_dict["employeeFullName"] = employee_full_name
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if work_date is not UNSET:
            field_dict["workDate"] = work_date
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if total_hours is not UNSET:
            field_dict["totalHours"] = total_hours
        if break_minutes is not UNSET:
            field_dict["breakMinutes"] = break_minutes
        if reason is not UNSET:
            field_dict["reason"] = reason
        if project_or_task is not UNSET:
            field_dict["projectOrTask"] = project_or_task
        if status is not UNSET:
            field_dict["status"] = status
        if rejection_reason is not UNSET:
            field_dict["rejectionReason"] = rejection_reason
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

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




        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_employee_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_full_name = _parse_employee_full_name(d.pop("employeeFullName", UNSET))


        def _parse_employee_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_code = _parse_employee_code(d.pop("employeeCode", UNSET))


        _work_date = d.pop("workDate", UNSET)
        work_date: datetime.date | Unset
        if isinstance(_work_date,  Unset):
            work_date = UNSET
        else:
            work_date = datetime.date.fromisoformat(_work_date)




        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        total_hours = d.pop("totalHours", UNSET)

        break_minutes = d.pop("breakMinutes", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_project_or_task(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_or_task = _parse_project_or_task(d.pop("projectOrTask", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_rejection_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rejection_reason = _parse_rejection_reason(d.pop("rejectionReason", UNSET))


        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decidedAt", UNSET))


        overtime_request_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_full_name=employee_full_name,
            employee_code=employee_code,
            work_date=work_date,
            start_time=start_time,
            end_time=end_time,
            total_hours=total_hours,
            break_minutes=break_minutes,
            reason=reason,
            project_or_task=project_or_task,
            status=status,
            rejection_reason=rejection_reason,
            submitted_at=submitted_at,
            decided_at=decided_at,
        )

        return overtime_request_dto

