from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.submit_leave_request_leave_type import check_submit_leave_request_leave_type
from ..models.submit_leave_request_leave_type import SubmitLeaveRequestLeaveType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="SubmitLeaveRequest")



@_attrs_define
class SubmitLeaveRequest:
    

    from_date: datetime.date
    """ Từ ngày """
    to_date: datetime.date
    """ Đến ngày """
    reason: None | str | Unset = UNSET
    """ Lý do """
    leave_type: SubmitLeaveRequestLeaveType | Unset = UNSET
    """ Loại phép """
    leave_symbol: None | str | Unset = UNSET
    """ Ký hiệu nghỉ trên bảng công """
    employee_id: None | Unset | UUID = UNSET
    """ Id nhân viên. Bắt buộc khi tài khoản gọi chưa gắn hồ sơ nhân viên. """
    approver_level_1_user_id: None | Unset | UUID = UNSET
    """ Id người duyệt cấp 1 """
    approver_level_2_user_id: None | Unset | UUID = UNSET
    """ Id người duyệt cấp 2. Bắt buộc khi gửi `approverLevel1UserId`. """





    def to_dict(self) -> dict[str, Any]:
        from_date = self.from_date.isoformat()

        to_date = self.to_date.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        leave_type: str | Unset = UNSET
        if not isinstance(self.leave_type, Unset):
            leave_type = self.leave_type


        leave_symbol: None | str | Unset
        if isinstance(self.leave_symbol, Unset):
            leave_symbol = UNSET
        else:
            leave_symbol = self.leave_symbol

        employee_id: None | str | Unset
        if isinstance(self.employee_id, Unset):
            employee_id = UNSET
        elif isinstance(self.employee_id, UUID):
            employee_id = str(self.employee_id)
        else:
            employee_id = self.employee_id

        approver_level_1_user_id: None | str | Unset
        if isinstance(self.approver_level_1_user_id, Unset):
            approver_level_1_user_id = UNSET
        elif isinstance(self.approver_level_1_user_id, UUID):
            approver_level_1_user_id = str(self.approver_level_1_user_id)
        else:
            approver_level_1_user_id = self.approver_level_1_user_id

        approver_level_2_user_id: None | str | Unset
        if isinstance(self.approver_level_2_user_id, Unset):
            approver_level_2_user_id = UNSET
        elif isinstance(self.approver_level_2_user_id, UUID):
            approver_level_2_user_id = str(self.approver_level_2_user_id)
        else:
            approver_level_2_user_id = self.approver_level_2_user_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fromDate": from_date,
            "toDate": to_date,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if leave_type is not UNSET:
            field_dict["leaveType"] = leave_type
        if leave_symbol is not UNSET:
            field_dict["leaveSymbol"] = leave_symbol
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if approver_level_1_user_id is not UNSET:
            field_dict["approverLevel1UserId"] = approver_level_1_user_id
        if approver_level_2_user_id is not UNSET:
            field_dict["approverLevel2UserId"] = approver_level_2_user_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_date = datetime.date.fromisoformat(d.pop("fromDate"))




        to_date = datetime.date.fromisoformat(d.pop("toDate"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        _leave_type = d.pop("leaveType", UNSET)
        leave_type: SubmitLeaveRequestLeaveType | Unset
        if isinstance(_leave_type,  Unset):
            leave_type = UNSET
        else:
            leave_type = check_submit_leave_request_leave_type(_leave_type)




        def _parse_leave_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_symbol = _parse_leave_symbol(d.pop("leaveSymbol", UNSET))


        def _parse_employee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employee_id_type_0 = UUID(data)



                return employee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        employee_id = _parse_employee_id(d.pop("employeeId", UNSET))


        def _parse_approver_level_1_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approver_level_1_user_id_type_0 = UUID(data)



                return approver_level_1_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approver_level_1_user_id = _parse_approver_level_1_user_id(d.pop("approverLevel1UserId", UNSET))


        def _parse_approver_level_2_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approver_level_2_user_id_type_0 = UUID(data)



                return approver_level_2_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approver_level_2_user_id = _parse_approver_level_2_user_id(d.pop("approverLevel2UserId", UNSET))


        submit_leave_request = cls(
            from_date=from_date,
            to_date=to_date,
            reason=reason,
            leave_type=leave_type,
            leave_symbol=leave_symbol,
            employee_id=employee_id,
            approver_level_1_user_id=approver_level_1_user_id,
            approver_level_2_user_id=approver_level_2_user_id,
        )

        return submit_leave_request

