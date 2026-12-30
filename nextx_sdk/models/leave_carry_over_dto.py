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






T = TypeVar("T", bound="LeaveCarryOverDto")



@_attrs_define
class LeaveCarryOverDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    leave_symbol_id: UUID | Unset = UNSET
    """ Id loại nghỉ phép """
    leave_symbol_code: None | str | Unset = UNSET
    """ Ký hiệu loại nghỉ phép """
    leave_symbol_name: None | str | Unset = UNSET
    """ Tên ký hiệu nghỉ """
    from_year: int | Unset = UNSET
    """ Chuyển từ năm """
    to_year: int | Unset = UNSET
    """ Chuyển sang năm """
    days_carried: float | Unset = UNSET
    """ Số ngày phép chuyển sang """
    capped_at: float | Unset = UNSET
    """ Số ngày tối đa được chuyển """
    expires_at: datetime.date | None | Unset = UNSET
    """ Hết hạn lúc """
    processed_at: datetime.datetime | Unset = UNSET
    """ Xử lý lúc """
    processed_by: UUID | Unset = UNSET
    """ Id người xử lý """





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

        leave_symbol_id: str | Unset = UNSET
        if not isinstance(self.leave_symbol_id, Unset):
            leave_symbol_id = str(self.leave_symbol_id)

        leave_symbol_code: None | str | Unset
        if isinstance(self.leave_symbol_code, Unset):
            leave_symbol_code = UNSET
        else:
            leave_symbol_code = self.leave_symbol_code

        leave_symbol_name: None | str | Unset
        if isinstance(self.leave_symbol_name, Unset):
            leave_symbol_name = UNSET
        else:
            leave_symbol_name = self.leave_symbol_name

        from_year = self.from_year

        to_year = self.to_year

        days_carried = self.days_carried

        capped_at = self.capped_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.date):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        processed_at: str | Unset = UNSET
        if not isinstance(self.processed_at, Unset):
            processed_at = self.processed_at.isoformat()

        processed_by: str | Unset = UNSET
        if not isinstance(self.processed_by, Unset):
            processed_by = str(self.processed_by)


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
        if leave_symbol_id is not UNSET:
            field_dict["leaveSymbolId"] = leave_symbol_id
        if leave_symbol_code is not UNSET:
            field_dict["leaveSymbolCode"] = leave_symbol_code
        if leave_symbol_name is not UNSET:
            field_dict["leaveSymbolName"] = leave_symbol_name
        if from_year is not UNSET:
            field_dict["fromYear"] = from_year
        if to_year is not UNSET:
            field_dict["toYear"] = to_year
        if days_carried is not UNSET:
            field_dict["daysCarried"] = days_carried
        if capped_at is not UNSET:
            field_dict["cappedAt"] = capped_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if processed_at is not UNSET:
            field_dict["processedAt"] = processed_at
        if processed_by is not UNSET:
            field_dict["processedBy"] = processed_by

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


        _leave_symbol_id = d.pop("leaveSymbolId", UNSET)
        leave_symbol_id: UUID | Unset
        if isinstance(_leave_symbol_id,  Unset):
            leave_symbol_id = UNSET
        else:
            leave_symbol_id = UUID(_leave_symbol_id)




        def _parse_leave_symbol_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_symbol_code = _parse_leave_symbol_code(d.pop("leaveSymbolCode", UNSET))


        def _parse_leave_symbol_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        leave_symbol_name = _parse_leave_symbol_name(d.pop("leaveSymbolName", UNSET))


        from_year = d.pop("fromYear", UNSET)

        to_year = d.pop("toYear", UNSET)

        days_carried = d.pop("daysCarried", UNSET)

        capped_at = d.pop("cappedAt", UNSET)

        def _parse_expires_at(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.date.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        _processed_at = d.pop("processedAt", UNSET)
        processed_at: datetime.datetime | Unset
        if isinstance(_processed_at,  Unset):
            processed_at = UNSET
        else:
            processed_at = datetime.datetime.fromisoformat(_processed_at)




        _processed_by = d.pop("processedBy", UNSET)
        processed_by: UUID | Unset
        if isinstance(_processed_by,  Unset):
            processed_by = UNSET
        else:
            processed_by = UUID(_processed_by)




        leave_carry_over_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            leave_symbol_id=leave_symbol_id,
            leave_symbol_code=leave_symbol_code,
            leave_symbol_name=leave_symbol_name,
            from_year=from_year,
            to_year=to_year,
            days_carried=days_carried,
            capped_at=capped_at,
            expires_at=expires_at,
            processed_at=processed_at,
            processed_by=processed_by,
        )

        return leave_carry_over_dto

