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
  from ..models.pt_session_member_request import PtSessionMemberRequest





T = TypeVar("T", bound="CreatePtSessionRequest")



@_attrs_define
class CreatePtSessionRequest:
    

    pt_user_id: UUID
    """ Id tài khoản huấn luyện viên """
    session_date: datetime.date
    """ Ngày tập """
    start_time: str
    """ Giờ bắt đầu """
    end_time: str
    """ Giờ kết thúc """
    session_type: None | str
    """ Loại buổi: `PERSONAL` cá nhân, `GROUP` nhóm, `CONSULTATION` tư vấn """
    members: list[PtSessionMemberRequest] | None
    """ Danh sách hội viên """
    notes: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pt_session_member_request import PtSessionMemberRequest # noqa: PLC0415
        pt_user_id = str(self.pt_user_id)

        session_date = self.session_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        session_type: None | str
        session_type = self.session_type

        members: list[dict[str, Any]] | None
        if isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item = members_type_0_item_data.to_dict()
                members.append(members_type_0_item)


        else:
            members = self.members

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "ptUserId": pt_user_id,
            "sessionDate": session_date,
            "startTime": start_time,
            "endTime": end_time,
            "sessionType": session_type,
            "members": members,
        })
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pt_session_member_request import PtSessionMemberRequest # noqa: PLC0415
        d = dict(src_dict)
        pt_user_id = UUID(d.pop("ptUserId"))




        session_date = datetime.date.fromisoformat(d.pop("sessionDate"))




        start_time = d.pop("startTime")

        end_time = d.pop("endTime")

        def _parse_session_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        session_type = _parse_session_type(d.pop("sessionType"))


        def _parse_members(data: object) -> list[PtSessionMemberRequest] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in (_members_type_0):
                    members_type_0_item = PtSessionMemberRequest.from_dict(members_type_0_item_data)



                    members_type_0.append(members_type_0_item)

                return members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PtSessionMemberRequest] | None, data)

        members = _parse_members(d.pop("members"))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        create_pt_session_request = cls(
            pt_user_id=pt_user_id,
            session_date=session_date,
            start_time=start_time,
            end_time=end_time,
            session_type=session_type,
            members=members,
            notes=notes,
        )

        return create_pt_session_request

