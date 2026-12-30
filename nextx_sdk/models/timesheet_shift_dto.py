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






T = TypeVar("T", bound="TimesheetShiftDto")



@_attrs_define
class TimesheetShiftDto:
    

    assignment_id: UUID
    """ Id lượt xếp ca, toàn số 0 khi chấm công ngoài ca """
    shift_name: None | str
    """ Tên ca """
    shift_color: None | str
    """ Màu của ca """
    scheduled_start: str
    """ Giờ bắt đầu theo ca """
    scheduled_end: str
    """ Giờ kết thúc theo ca """
    status: None | str
    """ Trạng thái """
    late_minutes: int
    """ Số phút đi trễ """
    in_progress: bool
    """ `true` khi đang trong ca """
    early_leave_minutes: int
    """ Số phút về sớm """
    check_in_at: datetime.datetime | None | Unset = UNSET
    """ Giờ vào đầu tiên """
    check_out_at: datetime.datetime | None | Unset = UNSET
    """ Giờ ra cuối cùng """
    worked_minutes: int | None | Unset = UNSET
    """ Số phút làm việc """





    def to_dict(self) -> dict[str, Any]:
        assignment_id = str(self.assignment_id)

        shift_name: None | str
        shift_name = self.shift_name

        shift_color: None | str
        shift_color = self.shift_color

        scheduled_start = self.scheduled_start

        scheduled_end = self.scheduled_end

        status: None | str
        status = self.status

        late_minutes = self.late_minutes

        in_progress = self.in_progress

        early_leave_minutes = self.early_leave_minutes

        check_in_at: None | str | Unset
        if isinstance(self.check_in_at, Unset):
            check_in_at = UNSET
        elif isinstance(self.check_in_at, datetime.datetime):
            check_in_at = self.check_in_at.isoformat()
        else:
            check_in_at = self.check_in_at

        check_out_at: None | str | Unset
        if isinstance(self.check_out_at, Unset):
            check_out_at = UNSET
        elif isinstance(self.check_out_at, datetime.datetime):
            check_out_at = self.check_out_at.isoformat()
        else:
            check_out_at = self.check_out_at

        worked_minutes: int | None | Unset
        if isinstance(self.worked_minutes, Unset):
            worked_minutes = UNSET
        else:
            worked_minutes = self.worked_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "assignmentId": assignment_id,
            "shiftName": shift_name,
            "shiftColor": shift_color,
            "scheduledStart": scheduled_start,
            "scheduledEnd": scheduled_end,
            "status": status,
            "lateMinutes": late_minutes,
            "inProgress": in_progress,
            "earlyLeaveMinutes": early_leave_minutes,
        })
        if check_in_at is not UNSET:
            field_dict["checkInAt"] = check_in_at
        if check_out_at is not UNSET:
            field_dict["checkOutAt"] = check_out_at
        if worked_minutes is not UNSET:
            field_dict["workedMinutes"] = worked_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assignment_id = UUID(d.pop("assignmentId"))




        def _parse_shift_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shift_name = _parse_shift_name(d.pop("shiftName"))


        def _parse_shift_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shift_color = _parse_shift_color(d.pop("shiftColor"))


        scheduled_start = d.pop("scheduledStart")

        scheduled_end = d.pop("scheduledEnd")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        late_minutes = d.pop("lateMinutes")

        in_progress = d.pop("inProgress")

        early_leave_minutes = d.pop("earlyLeaveMinutes")

        def _parse_check_in_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                check_in_at_type_0 = datetime.datetime.fromisoformat(data)



                return check_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        check_in_at = _parse_check_in_at(d.pop("checkInAt", UNSET))


        def _parse_check_out_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                check_out_at_type_0 = datetime.datetime.fromisoformat(data)



                return check_out_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        check_out_at = _parse_check_out_at(d.pop("checkOutAt", UNSET))


        def _parse_worked_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        worked_minutes = _parse_worked_minutes(d.pop("workedMinutes", UNSET))


        timesheet_shift_dto = cls(
            assignment_id=assignment_id,
            shift_name=shift_name,
            shift_color=shift_color,
            scheduled_start=scheduled_start,
            scheduled_end=scheduled_end,
            status=status,
            late_minutes=late_minutes,
            in_progress=in_progress,
            early_leave_minutes=early_leave_minutes,
            check_in_at=check_in_at,
            check_out_at=check_out_at,
            worked_minutes=worked_minutes,
        )

        return timesheet_shift_dto

