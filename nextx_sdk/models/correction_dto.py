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






T = TypeVar("T", bound="CorrectionDto")



@_attrs_define
class CorrectionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    date: datetime.date | Unset = UNSET
    """ Ngày """
    clock_in: datetime.datetime | None | Unset = UNSET
    """ Giờ vào """
    clock_out: datetime.datetime | None | Unset = UNSET
    """ Giờ ra """
    reason: None | str | Unset = UNSET
    """ Lý do """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """
    approved_by: None | Unset | UUID = UNSET
    """ Id người duyệt """
    approved_at: datetime.datetime | None | Unset = UNSET
    """ Duyệt lúc """
    approver_notes: None | str | Unset = UNSET
    """ Ghi chú của người duyệt """
    reject_reason: None | str | Unset = UNSET
    """ Lý do từ chối """
    corrects_recorded_time: bool | Unset = UNSET
    """ `true` để sửa giờ máy chấm công đã ghi """
    previous_clock_in: datetime.datetime | None | Unset = UNSET
    """ Giờ vào trước khi sửa """
    previous_clock_out: datetime.datetime | None | Unset = UNSET
    """ Giờ ra trước khi sửa """
    system_note: None | str | Unset = UNSET
    """ Ghi chú của hệ thống """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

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

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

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

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        approved_by: None | str | Unset
        if isinstance(self.approved_by, Unset):
            approved_by = UNSET
        elif isinstance(self.approved_by, UUID):
            approved_by = str(self.approved_by)
        else:
            approved_by = self.approved_by

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        approver_notes: None | str | Unset
        if isinstance(self.approver_notes, Unset):
            approver_notes = UNSET
        else:
            approver_notes = self.approver_notes

        reject_reason: None | str | Unset
        if isinstance(self.reject_reason, Unset):
            reject_reason = UNSET
        else:
            reject_reason = self.reject_reason

        corrects_recorded_time = self.corrects_recorded_time

        previous_clock_in: None | str | Unset
        if isinstance(self.previous_clock_in, Unset):
            previous_clock_in = UNSET
        elif isinstance(self.previous_clock_in, datetime.datetime):
            previous_clock_in = self.previous_clock_in.isoformat()
        else:
            previous_clock_in = self.previous_clock_in

        previous_clock_out: None | str | Unset
        if isinstance(self.previous_clock_out, Unset):
            previous_clock_out = UNSET
        elif isinstance(self.previous_clock_out, datetime.datetime):
            previous_clock_out = self.previous_clock_out.isoformat()
        else:
            previous_clock_out = self.previous_clock_out

        system_note: None | str | Unset
        if isinstance(self.system_note, Unset):
            system_note = UNSET
        else:
            system_note = self.system_note


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if date is not UNSET:
            field_dict["date"] = date
        if clock_in is not UNSET:
            field_dict["clockIn"] = clock_in
        if clock_out is not UNSET:
            field_dict["clockOut"] = clock_out
        if reason is not UNSET:
            field_dict["reason"] = reason
        if status is not UNSET:
            field_dict["status"] = status
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if approved_by is not UNSET:
            field_dict["approvedBy"] = approved_by
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if approver_notes is not UNSET:
            field_dict["approverNotes"] = approver_notes
        if reject_reason is not UNSET:
            field_dict["rejectReason"] = reject_reason
        if corrects_recorded_time is not UNSET:
            field_dict["correctsRecordedTime"] = corrects_recorded_time
        if previous_clock_in is not UNSET:
            field_dict["previousClockIn"] = previous_clock_in
        if previous_clock_out is not UNSET:
            field_dict["previousClockOut"] = previous_clock_out
        if system_note is not UNSET:
            field_dict["systemNote"] = system_note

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


        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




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


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        def _parse_approved_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_by_type_0 = UUID(data)



                return approved_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approved_by = _parse_approved_by(d.pop("approvedBy", UNSET))


        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)



                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approvedAt", UNSET))


        def _parse_approver_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approver_notes = _parse_approver_notes(d.pop("approverNotes", UNSET))


        def _parse_reject_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reject_reason = _parse_reject_reason(d.pop("rejectReason", UNSET))


        corrects_recorded_time = d.pop("correctsRecordedTime", UNSET)

        def _parse_previous_clock_in(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_clock_in_type_0 = datetime.datetime.fromisoformat(data)



                return previous_clock_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        previous_clock_in = _parse_previous_clock_in(d.pop("previousClockIn", UNSET))


        def _parse_previous_clock_out(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_clock_out_type_0 = datetime.datetime.fromisoformat(data)



                return previous_clock_out_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        previous_clock_out = _parse_previous_clock_out(d.pop("previousClockOut", UNSET))


        def _parse_system_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        system_note = _parse_system_note(d.pop("systemNote", UNSET))


        correction_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            date=date,
            clock_in=clock_in,
            clock_out=clock_out,
            reason=reason,
            status=status,
            submitted_at=submitted_at,
            approved_by=approved_by,
            approved_at=approved_at,
            approver_notes=approver_notes,
            reject_reason=reject_reason,
            corrects_recorded_time=corrects_recorded_time,
            previous_clock_in=previous_clock_in,
            previous_clock_out=previous_clock_out,
            system_note=system_note,
        )

        return correction_dto

