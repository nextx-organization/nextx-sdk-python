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

if TYPE_CHECKING:
  from ..models.leave_segment_dto import LeaveSegmentDto





T = TypeVar("T", bound="LeaveRequestListDto")



@_attrs_define
class LeaveRequestListDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    from_date: datetime.date | Unset = UNSET
    """ Từ ngày """
    to_date: datetime.date | Unset = UNSET
    """ Đến ngày """
    leave_type: None | str | Unset = UNSET
    """ Loại phép """
    leave_symbol: None | str | Unset = UNSET
    """ Ký hiệu nghỉ trên bảng công """
    leave_symbol_name: None | str | Unset = UNSET
    """ Tên ký hiệu nghỉ """
    reason: None | str | Unset = UNSET
    """ Lý do """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    approval_flow: None | str | Unset = UNSET
    """ Quy trình duyệt """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """
    remaining_leave_days: float | None | Unset = UNSET
    """ Số ngày phép còn lại """
    segments: list[LeaveSegmentDto] | None | Unset = UNSET
    """ Các đoạn """
    current_approver_user_id: None | Unset | UUID = UNSET
    """ Id người đang phải duyệt """
    next_approver_role: None | str | Unset = UNSET
    """ Vai trò người duyệt kế tiếp """





    def to_dict(self) -> dict[str, Any]:
        from ..models.leave_segment_dto import LeaveSegmentDto # noqa: PLC0415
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

        from_date: str | Unset = UNSET
        if not isinstance(self.from_date, Unset):
            from_date = self.from_date.isoformat()

        to_date: str | Unset = UNSET
        if not isinstance(self.to_date, Unset):
            to_date = self.to_date.isoformat()

        leave_type: None | str | Unset
        if isinstance(self.leave_type, Unset):
            leave_type = UNSET
        else:
            leave_type = self.leave_type

        leave_symbol: None | str | Unset
        if isinstance(self.leave_symbol, Unset):
            leave_symbol = UNSET
        else:
            leave_symbol = self.leave_symbol

        leave_symbol_name: None | str | Unset
        if isinstance(self.leave_symbol_name, Unset):
            leave_symbol_name = UNSET
        else:
            leave_symbol_name = self.leave_symbol_name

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

        approval_flow: None | str | Unset
        if isinstance(self.approval_flow, Unset):
            approval_flow = UNSET
        else:
            approval_flow = self.approval_flow

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        remaining_leave_days: float | None | Unset
        if isinstance(self.remaining_leave_days, Unset):
            remaining_leave_days = UNSET
        else:
            remaining_leave_days = self.remaining_leave_days

        segments: list[dict[str, Any]] | None | Unset
        if isinstance(self.segments, Unset):
            segments = UNSET
        elif isinstance(self.segments, list):
            segments = []
            for segments_type_0_item_data in self.segments:
                segments_type_0_item = segments_type_0_item_data.to_dict()
                segments.append(segments_type_0_item)


        else:
            segments = self.segments

        current_approver_user_id: None | str | Unset
        if isinstance(self.current_approver_user_id, Unset):
            current_approver_user_id = UNSET
        elif isinstance(self.current_approver_user_id, UUID):
            current_approver_user_id = str(self.current_approver_user_id)
        else:
            current_approver_user_id = self.current_approver_user_id

        next_approver_role: None | str | Unset
        if isinstance(self.next_approver_role, Unset):
            next_approver_role = UNSET
        else:
            next_approver_role = self.next_approver_role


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
        if from_date is not UNSET:
            field_dict["fromDate"] = from_date
        if to_date is not UNSET:
            field_dict["toDate"] = to_date
        if leave_type is not UNSET:
            field_dict["leaveType"] = leave_type
        if leave_symbol is not UNSET:
            field_dict["leaveSymbol"] = leave_symbol
        if leave_symbol_name is not UNSET:
            field_dict["leaveSymbolName"] = leave_symbol_name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if status is not UNSET:
            field_dict["status"] = status
        if approval_flow is not UNSET:
            field_dict["approvalFlow"] = approval_flow
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if remaining_leave_days is not UNSET:
            field_dict["remainingLeaveDays"] = remaining_leave_days
        if segments is not UNSET:
            field_dict["segments"] = segments
        if current_approver_user_id is not UNSET:
            field_dict["currentApproverUserId"] = current_approver_user_id
        if next_approver_role is not UNSET:
            field_dict["nextApproverRole"] = next_approver_role

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.leave_segment_dto import LeaveSegmentDto # noqa: PLC0415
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


        _from_date = d.pop("fromDate", UNSET)
        from_date: datetime.date | Unset
        if isinstance(_from_date,  Unset):
            from_date = UNSET
        else:
            from_date = datetime.date.fromisoformat(_from_date)




        _to_date = d.pop("toDate", UNSET)
        to_date: datetime.date | Unset
        if isinstance(_to_date,  Unset):
            to_date = UNSET
        else:
            to_date = datetime.date.fromisoformat(_to_date)




        def _parse_leave_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_type = _parse_leave_type(d.pop("leaveType", UNSET))


        def _parse_leave_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_symbol = _parse_leave_symbol(d.pop("leaveSymbol", UNSET))


        def _parse_leave_symbol_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_symbol_name = _parse_leave_symbol_name(d.pop("leaveSymbolName", UNSET))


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


        def _parse_approval_flow(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approval_flow = _parse_approval_flow(d.pop("approvalFlow", UNSET))


        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        def _parse_remaining_leave_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        remaining_leave_days = _parse_remaining_leave_days(d.pop("remainingLeaveDays", UNSET))


        def _parse_segments(data: object) -> list[LeaveSegmentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segments_type_0 = []
                _segments_type_0 = data
                for segments_type_0_item_data in (_segments_type_0):
                    segments_type_0_item = LeaveSegmentDto.from_dict(segments_type_0_item_data)



                    segments_type_0.append(segments_type_0_item)

                return segments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeaveSegmentDto] | None | Unset, data)

        segments = _parse_segments(d.pop("segments", UNSET))


        def _parse_current_approver_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_approver_user_id_type_0 = UUID(data)



                return current_approver_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        current_approver_user_id = _parse_current_approver_user_id(d.pop("currentApproverUserId", UNSET))


        def _parse_next_approver_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_approver_role = _parse_next_approver_role(d.pop("nextApproverRole", UNSET))


        leave_request_list_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            from_date=from_date,
            to_date=to_date,
            leave_type=leave_type,
            leave_symbol=leave_symbol,
            leave_symbol_name=leave_symbol_name,
            reason=reason,
            status=status,
            approval_flow=approval_flow,
            submitted_at=submitted_at,
            remaining_leave_days=remaining_leave_days,
            segments=segments,
            current_approver_user_id=current_approver_user_id,
            next_approver_role=next_approver_role,
        )

        return leave_request_list_dto

