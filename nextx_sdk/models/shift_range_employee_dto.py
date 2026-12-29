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
  from ..models.shift_range_employee_dto_leave_symbols_type_0 import ShiftRangeEmployeeDtoLeaveSymbolsType0
  from ..models.shift_range_employee_dto_shifts_type_0 import ShiftRangeEmployeeDtoShiftsType0





T = TypeVar("T", bound="ShiftRangeEmployeeDto")



@_attrs_define
class ShiftRangeEmployeeDto:
    

    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    shifts: None | ShiftRangeEmployeeDtoShiftsType0 | Unset = UNSET
    """ Các ca """
    leave_symbols: None | ShiftRangeEmployeeDtoLeaveSymbolsType0 | Unset = UNSET
    """ Các ký hiệu nghỉ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.shift_range_employee_dto_leave_symbols_type_0 import ShiftRangeEmployeeDtoLeaveSymbolsType0 # noqa: PLC0415
        from ..models.shift_range_employee_dto_shifts_type_0 import ShiftRangeEmployeeDtoShiftsType0 # noqa: PLC0415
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

        shifts: dict[str, Any] | None | Unset
        if isinstance(self.shifts, Unset):
            shifts = UNSET
        elif isinstance(self.shifts, ShiftRangeEmployeeDtoShiftsType0):
            shifts = self.shifts.to_dict()
        else:
            shifts = self.shifts

        leave_symbols: dict[str, Any] | None | Unset
        if isinstance(self.leave_symbols, Unset):
            leave_symbols = UNSET
        elif isinstance(self.leave_symbols, ShiftRangeEmployeeDtoLeaveSymbolsType0):
            leave_symbols = self.leave_symbols.to_dict()
        else:
            leave_symbols = self.leave_symbols


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if shifts is not UNSET:
            field_dict["shifts"] = shifts
        if leave_symbols is not UNSET:
            field_dict["leaveSymbols"] = leave_symbols

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shift_range_employee_dto_leave_symbols_type_0 import ShiftRangeEmployeeDtoLeaveSymbolsType0 # noqa: PLC0415
        from ..models.shift_range_employee_dto_shifts_type_0 import ShiftRangeEmployeeDtoShiftsType0 # noqa: PLC0415
        d = dict(src_dict)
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


        def _parse_shifts(data: object) -> None | ShiftRangeEmployeeDtoShiftsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shifts_type_0 = ShiftRangeEmployeeDtoShiftsType0.from_dict(data)



                return shifts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ShiftRangeEmployeeDtoShiftsType0 | Unset, data)

        shifts = _parse_shifts(d.pop("shifts", UNSET))


        def _parse_leave_symbols(data: object) -> None | ShiftRangeEmployeeDtoLeaveSymbolsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                leave_symbols_type_0 = ShiftRangeEmployeeDtoLeaveSymbolsType0.from_dict(data)



                return leave_symbols_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ShiftRangeEmployeeDtoLeaveSymbolsType0 | Unset, data)

        leave_symbols = _parse_leave_symbols(d.pop("leaveSymbols", UNSET))


        shift_range_employee_dto = cls(
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            shifts=shifts,
            leave_symbols=leave_symbols,
        )

        return shift_range_employee_dto

