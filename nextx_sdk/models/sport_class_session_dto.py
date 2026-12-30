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






T = TypeVar("T", bound="SportClassSessionDto")



@_attrs_define
class SportClassSessionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    class_id: UUID | Unset = UNSET
    """ Id lớp """
    class_code: None | str | Unset = UNSET
    """ Mã lớp """
    class_name: None | str | Unset = UNSET
    """ Tên lớp """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    date: datetime.date | Unset = UNSET
    """ Ngày """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    line_id: None | Unset | UUID = UNSET
    """ Id sân """
    line_name: None | str | Unset = UNSET
    """ Tên sân """
    coach_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên """
    coach_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    line_block_id: None | Unset | UUID = UNSET
    """ Id lần giữ sân """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    attendance_count: int | Unset = UNSET
    """ Số người đã điểm danh """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        class_id: str | Unset = UNSET
        if not isinstance(self.class_id, Unset):
            class_id = str(self.class_id)

        class_code: None | str | Unset
        if isinstance(self.class_code, Unset):
            class_code = UNSET
        else:
            class_code = self.class_code

        class_name: None | str | Unset
        if isinstance(self.class_name, Unset):
            class_name = UNSET
        else:
            class_name = self.class_name

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        line_id: None | str | Unset
        if isinstance(self.line_id, Unset):
            line_id = UNSET
        elif isinstance(self.line_id, UUID):
            line_id = str(self.line_id)
        else:
            line_id = self.line_id

        line_name: None | str | Unset
        if isinstance(self.line_name, Unset):
            line_name = UNSET
        else:
            line_name = self.line_name

        coach_id: None | str | Unset
        if isinstance(self.coach_id, Unset):
            coach_id = UNSET
        elif isinstance(self.coach_id, UUID):
            coach_id = str(self.coach_id)
        else:
            coach_id = self.coach_id

        coach_name: None | str | Unset
        if isinstance(self.coach_name, Unset):
            coach_name = UNSET
        else:
            coach_name = self.coach_name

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

        line_block_id: None | str | Unset
        if isinstance(self.line_block_id, Unset):
            line_block_id = UNSET
        elif isinstance(self.line_block_id, UUID):
            line_block_id = str(self.line_block_id)
        else:
            line_block_id = self.line_block_id

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        attendance_count = self.attendance_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if class_id is not UNSET:
            field_dict["classId"] = class_id
        if class_code is not UNSET:
            field_dict["classCode"] = class_code
        if class_name is not UNSET:
            field_dict["className"] = class_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if date is not UNSET:
            field_dict["date"] = date
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if line_id is not UNSET:
            field_dict["lineId"] = line_id
        if line_name is not UNSET:
            field_dict["lineName"] = line_name
        if coach_id is not UNSET:
            field_dict["coachId"] = coach_id
        if coach_name is not UNSET:
            field_dict["coachName"] = coach_name
        if status is not UNSET:
            field_dict["status"] = status
        if note is not UNSET:
            field_dict["note"] = note
        if line_block_id is not UNSET:
            field_dict["lineBlockId"] = line_block_id
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if attendance_count is not UNSET:
            field_dict["attendanceCount"] = attendance_count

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




        _class_id = d.pop("classId", UNSET)
        class_id: UUID | Unset
        if isinstance(_class_id,  Unset):
            class_id = UNSET
        else:
            class_id = UUID(_class_id)




        def _parse_class_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_code = _parse_class_code(d.pop("classCode", UNSET))


        def _parse_class_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_name = _parse_class_name(d.pop("className", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        def _parse_line_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                line_id_type_0 = UUID(data)



                return line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        line_id = _parse_line_id(d.pop("lineId", UNSET))


        def _parse_line_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_name = _parse_line_name(d.pop("lineName", UNSET))


        def _parse_coach_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                coach_id_type_0 = UUID(data)



                return coach_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        coach_id = _parse_coach_id(d.pop("coachId", UNSET))


        def _parse_coach_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        coach_name = _parse_coach_name(d.pop("coachName", UNSET))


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


        def _parse_line_block_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                line_block_id_type_0 = UUID(data)



                return line_block_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        line_block_id = _parse_line_block_id(d.pop("lineBlockId", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        attendance_count = d.pop("attendanceCount", UNSET)

        sport_class_session_dto = cls(
            id=id,
            class_id=class_id,
            class_code=class_code,
            class_name=class_name,
            branch_id=branch_id,
            date=date,
            start_time=start_time,
            end_time=end_time,
            line_id=line_id,
            line_name=line_name,
            coach_id=coach_id,
            coach_name=coach_name,
            status=status,
            note=note,
            line_block_id=line_block_id,
            cancel_reason=cancel_reason,
            attendance_count=attendance_count,
        )

        return sport_class_session_dto

