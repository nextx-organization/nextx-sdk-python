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






T = TypeVar("T", bound="SubmitCorrectionRequest")



@_attrs_define
class SubmitCorrectionRequest:
    

    reason: None | str
    """ Lý do """
    date: datetime.date | Unset = UNSET
    """ Ngày """
    clock_in: datetime.datetime | None | Unset = UNSET
    """ Giờ vào """
    clock_out: datetime.datetime | None | Unset = UNSET
    """ Giờ ra """
    employee_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    corrects_recorded_time: bool | Unset = UNSET
    """ `true` để sửa giờ máy chấm công đã ghi """





    def to_dict(self) -> dict[str, Any]:
        reason: None | str
        reason = self.reason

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

        employee_id: None | str | Unset
        if isinstance(self.employee_id, Unset):
            employee_id = UNSET
        elif isinstance(self.employee_id, UUID):
            employee_id = str(self.employee_id)
        else:
            employee_id = self.employee_id

        corrects_recorded_time = self.corrects_recorded_time


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "reason": reason,
        })
        if date is not UNSET:
            field_dict["date"] = date
        if clock_in is not UNSET:
            field_dict["clockIn"] = clock_in
        if clock_out is not UNSET:
            field_dict["clockOut"] = clock_out
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if corrects_recorded_time is not UNSET:
            field_dict["correctsRecordedTime"] = corrects_recorded_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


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


        corrects_recorded_time = d.pop("correctsRecordedTime", UNSET)

        submit_correction_request = cls(
            reason=reason,
            date=date,
            clock_in=clock_in,
            clock_out=clock_out,
            employee_id=employee_id,
            corrects_recorded_time=corrects_recorded_time,
        )

        return submit_correction_request

