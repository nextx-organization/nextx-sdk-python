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






T = TypeVar("T", bound="ExpiringContractDto")



@_attrs_define
class ExpiringContractDto:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    department_name: None | str | Unset = UNSET
    """ Tên phòng ban """
    contract_type: None | str | Unset = UNSET
    """ Loại hợp đồng """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    days_until_expiry: int | Unset = UNSET
    """ Số ngày đến khi hết hạn """
    warning_level: None | str | Unset = UNSET
    """ Mức cảnh báo """





    def to_dict(self) -> dict[str, Any]:
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        contract_code: None | str | Unset
        if isinstance(self.contract_code, Unset):
            contract_code = UNSET
        else:
            contract_code = self.contract_code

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

        department_name: None | str | Unset
        if isinstance(self.department_name, Unset):
            department_name = UNSET
        else:
            department_name = self.department_name

        contract_type: None | str | Unset
        if isinstance(self.contract_type, Unset):
            contract_type = UNSET
        else:
            contract_type = self.contract_type

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        days_until_expiry = self.days_until_expiry

        warning_level: None | str | Unset
        if isinstance(self.warning_level, Unset):
            warning_level = UNSET
        else:
            warning_level = self.warning_level


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_code is not UNSET:
            field_dict["contractCode"] = contract_code
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if department_name is not UNSET:
            field_dict["departmentName"] = department_name
        if contract_type is not UNSET:
            field_dict["contractType"] = contract_type
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if days_until_expiry is not UNSET:
            field_dict["daysUntilExpiry"] = days_until_expiry
        if warning_level is not UNSET:
            field_dict["warningLevel"] = warning_level

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        def _parse_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_code = _parse_contract_code(d.pop("contractCode", UNSET))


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


        def _parse_department_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department_name = _parse_department_name(d.pop("departmentName", UNSET))


        def _parse_contract_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_type = _parse_contract_type(d.pop("contractType", UNSET))


        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)




        days_until_expiry = d.pop("daysUntilExpiry", UNSET)

        def _parse_warning_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warning_level = _parse_warning_level(d.pop("warningLevel", UNSET))


        expiring_contract_dto = cls(
            contract_id=contract_id,
            contract_code=contract_code,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            department_name=department_name,
            contract_type=contract_type,
            end_date=end_date,
            days_until_expiry=days_until_expiry,
            warning_level=warning_level,
        )

        return expiring_contract_dto

