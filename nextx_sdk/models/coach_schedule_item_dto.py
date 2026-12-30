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






T = TypeVar("T", bound="CoachScheduleItemDto")



@_attrs_define
class CoachScheduleItemDto:
    

    session_id: UUID | Unset = UNSET
    """ Id buổi học """
    class_id: UUID | Unset = UNSET
    """ Id lớp """
    class_code: None | str | Unset = UNSET
    """ Mã lớp """
    class_name: None | str | Unset = UNSET
    """ Tên lớp """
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
    status: None | str | Unset = UNSET
    """ Trạng thái """
    is_substitute: bool | Unset = UNSET
    """ `true` khi dạy thay """
    enrolled_count: int | Unset = UNSET
    """ Số học viên đã đăng ký """





    def to_dict(self) -> dict[str, Any]:
        session_id: str | Unset = UNSET
        if not isinstance(self.session_id, Unset):
            session_id = str(self.session_id)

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        is_substitute = self.is_substitute

        enrolled_count = self.enrolled_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if class_id is not UNSET:
            field_dict["classId"] = class_id
        if class_code is not UNSET:
            field_dict["classCode"] = class_code
        if class_name is not UNSET:
            field_dict["className"] = class_name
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
        if status is not UNSET:
            field_dict["status"] = status
        if is_substitute is not UNSET:
            field_dict["isSubstitute"] = is_substitute
        if enrolled_count is not UNSET:
            field_dict["enrolledCount"] = enrolled_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _session_id = d.pop("sessionId", UNSET)
        session_id: UUID | Unset
        if isinstance(_session_id,  Unset):
            session_id = UNSET
        else:
            session_id = UUID(_session_id)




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


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        is_substitute = d.pop("isSubstitute", UNSET)

        enrolled_count = d.pop("enrolledCount", UNSET)

        coach_schedule_item_dto = cls(
            session_id=session_id,
            class_id=class_id,
            class_code=class_code,
            class_name=class_name,
            date=date,
            start_time=start_time,
            end_time=end_time,
            line_id=line_id,
            line_name=line_name,
            status=status,
            is_substitute=is_substitute,
            enrolled_count=enrolled_count,
        )

        return coach_schedule_item_dto

