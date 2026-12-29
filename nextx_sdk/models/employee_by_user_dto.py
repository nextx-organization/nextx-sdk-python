from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="EmployeeByUserDto")



@_attrs_define
class EmployeeByUserDto:
    

    user_id: UUID | Unset = UNSET
    """ Id tài khoản """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    code: None | str | Unset = UNSET
    """ Mã """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    org_unit_name: None | str | Unset = UNSET
    """ Tên phòng ban """
    position_name: None | str | Unset = UNSET
    """ Tên chức vụ """





    def to_dict(self) -> dict[str, Any]:
        user_id: str | Unset = UNSET
        if not isinstance(self.user_id, Unset):
            user_id = str(self.user_id)

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if code is not UNSET:
            field_dict["code"] = code
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if org_unit_name is not UNSET:
            field_dict["orgUnitName"] = org_unit_name
        if position_name is not UNSET:
            field_dict["positionName"] = position_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _user_id = d.pop("userId", UNSET)
        user_id: UUID | Unset
        if isinstance(_user_id,  Unset):
            user_id = UNSET
        else:
            user_id = UUID(_user_id)




        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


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


        employee_by_user_dto = cls(
            user_id=user_id,
            employee_id=employee_id,
            code=code,
            full_name=full_name,
            org_unit_name=org_unit_name,
            position_name=position_name,
        )

        return employee_by_user_dto

