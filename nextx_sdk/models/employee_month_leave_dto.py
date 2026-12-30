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






T = TypeVar("T", bound="EmployeeMonthLeaveDto")



@_attrs_define
class EmployeeMonthLeaveDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    from_date: datetime.date | Unset = UNSET
    """ Từ ngày """
    to_date: datetime.date | Unset = UNSET
    """ Đến ngày """
    leave_symbol: None | str | Unset = UNSET
    """ Ký hiệu nghỉ trên bảng công """
    leave_type: None | str | Unset = UNSET
    """ Loại phép """
    reason: None | str | Unset = UNSET
    """ Lý do """
    status: None | str | Unset = UNSET
    """ Trạng thái """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        from_date: str | Unset = UNSET
        if not isinstance(self.from_date, Unset):
            from_date = self.from_date.isoformat()

        to_date: str | Unset = UNSET
        if not isinstance(self.to_date, Unset):
            to_date = self.to_date.isoformat()

        leave_symbol: None | str | Unset
        if isinstance(self.leave_symbol, Unset):
            leave_symbol = UNSET
        else:
            leave_symbol = self.leave_symbol

        leave_type: None | str | Unset
        if isinstance(self.leave_type, Unset):
            leave_type = UNSET
        else:
            leave_type = self.leave_type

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if from_date is not UNSET:
            field_dict["fromDate"] = from_date
        if to_date is not UNSET:
            field_dict["toDate"] = to_date
        if leave_symbol is not UNSET:
            field_dict["leaveSymbol"] = leave_symbol
        if leave_type is not UNSET:
            field_dict["leaveType"] = leave_type
        if reason is not UNSET:
            field_dict["reason"] = reason
        if status is not UNSET:
            field_dict["status"] = status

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




        def _parse_leave_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_symbol = _parse_leave_symbol(d.pop("leaveSymbol", UNSET))


        def _parse_leave_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_type = _parse_leave_type(d.pop("leaveType", UNSET))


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


        employee_month_leave_dto = cls(
            id=id,
            from_date=from_date,
            to_date=to_date,
            leave_symbol=leave_symbol,
            leave_type=leave_type,
            reason=reason,
            status=status,
        )

        return employee_month_leave_dto

