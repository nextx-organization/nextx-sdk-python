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
  from ..models.clock_record_dto import ClockRecordDto





T = TypeVar("T", bound="AttendanceRawDto")



@_attrs_define
class AttendanceRawDto:
    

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
    clock_records: list[ClockRecordDto] | None | Unset = UNSET
    """ Các lượt chấm công """
    assigned_shift: None | str | Unset = UNSET
    """ Ca được xếp """
    resolved_symbol: None | str | Unset = UNSET
    """ Ký hiệu công đã tính """
    is_manual_override: bool | Unset = UNSET
    """ Nhân viên cho vào bằng tay """





    def to_dict(self) -> dict[str, Any]:
        from ..models.clock_record_dto import ClockRecordDto # noqa: PLC0415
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

        clock_records: list[dict[str, Any]] | None | Unset
        if isinstance(self.clock_records, Unset):
            clock_records = UNSET
        elif isinstance(self.clock_records, list):
            clock_records = []
            for clock_records_type_0_item_data in self.clock_records:
                clock_records_type_0_item = clock_records_type_0_item_data.to_dict()
                clock_records.append(clock_records_type_0_item)


        else:
            clock_records = self.clock_records

        assigned_shift: None | str | Unset
        if isinstance(self.assigned_shift, Unset):
            assigned_shift = UNSET
        else:
            assigned_shift = self.assigned_shift

        resolved_symbol: None | str | Unset
        if isinstance(self.resolved_symbol, Unset):
            resolved_symbol = UNSET
        else:
            resolved_symbol = self.resolved_symbol

        is_manual_override = self.is_manual_override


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
        if clock_records is not UNSET:
            field_dict["clockRecords"] = clock_records
        if assigned_shift is not UNSET:
            field_dict["assignedShift"] = assigned_shift
        if resolved_symbol is not UNSET:
            field_dict["resolvedSymbol"] = resolved_symbol
        if is_manual_override is not UNSET:
            field_dict["isManualOverride"] = is_manual_override

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clock_record_dto import ClockRecordDto # noqa: PLC0415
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




        def _parse_clock_records(data: object) -> list[ClockRecordDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                clock_records_type_0 = []
                _clock_records_type_0 = data
                for clock_records_type_0_item_data in (_clock_records_type_0):
                    clock_records_type_0_item = ClockRecordDto.from_dict(clock_records_type_0_item_data)



                    clock_records_type_0.append(clock_records_type_0_item)

                return clock_records_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClockRecordDto] | None | Unset, data)

        clock_records = _parse_clock_records(d.pop("clockRecords", UNSET))


        def _parse_assigned_shift(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_shift = _parse_assigned_shift(d.pop("assignedShift", UNSET))


        def _parse_resolved_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolved_symbol = _parse_resolved_symbol(d.pop("resolvedSymbol", UNSET))


        is_manual_override = d.pop("isManualOverride", UNSET)

        attendance_raw_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            date=date,
            clock_records=clock_records,
            assigned_shift=assigned_shift,
            resolved_symbol=resolved_symbol,
            is_manual_override=is_manual_override,
        )

        return attendance_raw_dto

