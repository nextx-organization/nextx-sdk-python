from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.member_attendance_request_attendance_status import check_member_attendance_request_attendance_status
from ..models.member_attendance_request_attendance_status import MemberAttendanceRequestAttendanceStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MemberAttendanceRequest")



@_attrs_define
class MemberAttendanceRequest:
    

    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    attendance_status: MemberAttendanceRequestAttendanceStatus
    """ Trạng thái điểm danh """





    def to_dict(self) -> dict[str, Any]:
        gym_profile_id = str(self.gym_profile_id)

        attendance_status: str = self.attendance_status


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "gymProfileId": gym_profile_id,
            "attendanceStatus": attendance_status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gym_profile_id = UUID(d.pop("gymProfileId"))




        attendance_status = check_member_attendance_request_attendance_status(d.pop("attendanceStatus"))




        member_attendance_request = cls(
            gym_profile_id=gym_profile_id,
            attendance_status=attendance_status,
        )

        return member_attendance_request

