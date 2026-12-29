from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="IntegrationPtSessionMemberDto")



@_attrs_define
class IntegrationPtSessionMemberDto:
    

    member_id: UUID
    """ Id hội viên """
    attendance_status: None | str
    """ Trạng thái điểm danh """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """





    def to_dict(self) -> dict[str, Any]:
        member_id = str(self.member_id)

        attendance_status: None | str
        attendance_status = self.attendance_status

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "memberId": member_id,
            "attendanceStatus": attendance_status,
        })
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        member_id = UUID(d.pop("memberId"))




        def _parse_attendance_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attendance_status = _parse_attendance_status(d.pop("attendanceStatus"))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        integration_pt_session_member_dto = cls(
            member_id=member_id,
            attendance_status=attendance_status,
            member_code=member_code,
        )

        return integration_pt_session_member_dto

