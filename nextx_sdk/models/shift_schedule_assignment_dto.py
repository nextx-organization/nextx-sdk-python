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
  from ..models.shift_segment_dto import ShiftSegmentDto





T = TypeVar("T", bound="ShiftScheduleAssignmentDto")



@_attrs_define
class ShiftScheduleAssignmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    work_date: datetime.date | Unset = UNSET
    """ Ngày làm """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    shift_template_id: UUID | Unset = UNSET
    """ Id mẫu ca làm """
    shift_name: None | str | Unset = UNSET
    """ Tên ca """
    color_hex: None | str | Unset = UNSET
    """ Mã màu """
    segments: list[ShiftSegmentDto] | None | Unset = UNSET
    """ Các đoạn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.shift_segment_dto import ShiftSegmentDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        employee_name: None | str | Unset
        if isinstance(self.employee_name, Unset):
            employee_name = UNSET
        else:
            employee_name = self.employee_name

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        work_date: str | Unset = UNSET
        if not isinstance(self.work_date, Unset):
            work_date = self.work_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        shift_template_id: str | Unset = UNSET
        if not isinstance(self.shift_template_id, Unset):
            shift_template_id = str(self.shift_template_id)

        shift_name: None | str | Unset
        if isinstance(self.shift_name, Unset):
            shift_name = UNSET
        else:
            shift_name = self.shift_name

        color_hex: None | str | Unset
        if isinstance(self.color_hex, Unset):
            color_hex = UNSET
        else:
            color_hex = self.color_hex

        segments: list[dict[str, Any]] | None | Unset
        if isinstance(self.segments, Unset):
            segments = UNSET
        elif isinstance(self.segments, list):
            segments = []
            for segments_type_0_item_data in self.segments:
                segments_type_0_item = segments_type_0_item_data.to_dict()
                segments.append(segments_type_0_item)


        else:
            segments = self.segments


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if work_date is not UNSET:
            field_dict["workDate"] = work_date
        if status is not UNSET:
            field_dict["status"] = status
        if note is not UNSET:
            field_dict["note"] = note
        if shift_template_id is not UNSET:
            field_dict["shiftTemplateId"] = shift_template_id
        if shift_name is not UNSET:
            field_dict["shiftName"] = shift_name
        if color_hex is not UNSET:
            field_dict["colorHex"] = color_hex
        if segments is not UNSET:
            field_dict["segments"] = segments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shift_segment_dto import ShiftSegmentDto # noqa: PLC0415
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




        def _parse_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_name = _parse_employee_name(d.pop("employeeName", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        _work_date = d.pop("workDate", UNSET)
        work_date: datetime.date | Unset
        if isinstance(_work_date,  Unset):
            work_date = UNSET
        else:
            work_date = datetime.date.fromisoformat(_work_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        _shift_template_id = d.pop("shiftTemplateId", UNSET)
        shift_template_id: UUID | Unset
        if isinstance(_shift_template_id,  Unset):
            shift_template_id = UNSET
        else:
            shift_template_id = UUID(_shift_template_id)




        def _parse_shift_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shift_name = _parse_shift_name(d.pop("shiftName", UNSET))


        def _parse_color_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color_hex = _parse_color_hex(d.pop("colorHex", UNSET))


        def _parse_segments(data: object) -> list[ShiftSegmentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segments_type_0 = []
                _segments_type_0 = data
                for segments_type_0_item_data in (_segments_type_0):
                    segments_type_0_item = ShiftSegmentDto.from_dict(segments_type_0_item_data)



                    segments_type_0.append(segments_type_0_item)

                return segments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ShiftSegmentDto] | None | Unset, data)

        segments = _parse_segments(d.pop("segments", UNSET))


        shift_schedule_assignment_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_name=employee_name,
            branch_id=branch_id,
            work_date=work_date,
            status=status,
            note=note,
            shift_template_id=shift_template_id,
            shift_name=shift_name,
            color_hex=color_hex,
            segments=segments,
        )

        return shift_schedule_assignment_dto

