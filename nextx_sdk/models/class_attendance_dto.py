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






T = TypeVar("T", bound="ClassAttendanceDto")



@_attrs_define
class ClassAttendanceDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    session_id: UUID | Unset = UNSET
    """ Id buổi học """
    enrollment_id: UUID | Unset = UNSET
    """ Id lượt đăng ký """
    profile_id: UUID | Unset = UNSET
    """ Id người chơi """
    profile_name: None | str | Unset = UNSET
    """ Tên người chơi """
    status: None | str | Unset = UNSET
    """ Kết quả điểm danh, ví dụ `Present` có mặt, `Absent` vắng không phép """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    marked_at: datetime.datetime | Unset = UNSET
    """ Thời điểm điểm danh """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        session_id: str | Unset = UNSET
        if not isinstance(self.session_id, Unset):
            session_id = str(self.session_id)

        enrollment_id: str | Unset = UNSET
        if not isinstance(self.enrollment_id, Unset):
            enrollment_id = str(self.enrollment_id)

        profile_id: str | Unset = UNSET
        if not isinstance(self.profile_id, Unset):
            profile_id = str(self.profile_id)

        profile_name: None | str | Unset
        if isinstance(self.profile_name, Unset):
            profile_name = UNSET
        else:
            profile_name = self.profile_name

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

        marked_at: str | Unset = UNSET
        if not isinstance(self.marked_at, Unset):
            marked_at = self.marked_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if enrollment_id is not UNSET:
            field_dict["enrollmentId"] = enrollment_id
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if profile_name is not UNSET:
            field_dict["profileName"] = profile_name
        if status is not UNSET:
            field_dict["status"] = status
        if note is not UNSET:
            field_dict["note"] = note
        if marked_at is not UNSET:
            field_dict["markedAt"] = marked_at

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




        _session_id = d.pop("sessionId", UNSET)
        session_id: UUID | Unset
        if isinstance(_session_id,  Unset):
            session_id = UNSET
        else:
            session_id = UUID(_session_id)




        _enrollment_id = d.pop("enrollmentId", UNSET)
        enrollment_id: UUID | Unset
        if isinstance(_enrollment_id,  Unset):
            enrollment_id = UNSET
        else:
            enrollment_id = UUID(_enrollment_id)




        _profile_id = d.pop("profileId", UNSET)
        profile_id: UUID | Unset
        if isinstance(_profile_id,  Unset):
            profile_id = UNSET
        else:
            profile_id = UUID(_profile_id)




        def _parse_profile_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_name = _parse_profile_name(d.pop("profileName", UNSET))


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


        _marked_at = d.pop("markedAt", UNSET)
        marked_at: datetime.datetime | Unset
        if isinstance(_marked_at,  Unset):
            marked_at = UNSET
        else:
            marked_at = datetime.datetime.fromisoformat(_marked_at)




        class_attendance_dto = cls(
            id=id,
            session_id=session_id,
            enrollment_id=enrollment_id,
            profile_id=profile_id,
            profile_name=profile_name,
            status=status,
            note=note,
            marked_at=marked_at,
        )

        return class_attendance_dto

