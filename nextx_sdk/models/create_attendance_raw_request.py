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
  from ..models.clock_record_input import ClockRecordInput





T = TypeVar("T", bound="CreateAttendanceRawRequest")



@_attrs_define
class CreateAttendanceRawRequest:
    

    employee_id: UUID
    """ Id nhân viên """
    date: datetime.date
    """ Ngày """
    clock_records: list[ClockRecordInput] | None
    """ Các lượt chấm công """
    notes: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.clock_record_input import ClockRecordInput # noqa: PLC0415
        employee_id = str(self.employee_id)

        date = self.date.isoformat()

        clock_records: list[dict[str, Any]] | None
        if isinstance(self.clock_records, list):
            clock_records = []
            for clock_records_type_0_item_data in self.clock_records:
                clock_records_type_0_item = clock_records_type_0_item_data.to_dict()
                clock_records.append(clock_records_type_0_item)


        else:
            clock_records = self.clock_records

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "employeeId": employee_id,
            "date": date,
            "clockRecords": clock_records,
        })
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clock_record_input import ClockRecordInput # noqa: PLC0415
        d = dict(src_dict)
        employee_id = UUID(d.pop("employeeId"))




        date = datetime.date.fromisoformat(d.pop("date"))




        def _parse_clock_records(data: object) -> list[ClockRecordInput] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                clock_records_type_0 = []
                _clock_records_type_0 = data
                for clock_records_type_0_item_data in (_clock_records_type_0):
                    clock_records_type_0_item = ClockRecordInput.from_dict(clock_records_type_0_item_data)



                    clock_records_type_0.append(clock_records_type_0_item)

                return clock_records_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClockRecordInput] | None, data)

        clock_records = _parse_clock_records(d.pop("clockRecords"))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        create_attendance_raw_request = cls(
            employee_id=employee_id,
            date=date,
            clock_records=clock_records,
            notes=notes,
        )

        return create_attendance_raw_request

