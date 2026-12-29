from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_pt_session_request_session_type import check_update_pt_session_request_session_type
from ..models.update_pt_session_request_session_type import UpdatePtSessionRequestSessionType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.pt_session_member_request import PtSessionMemberRequest





T = TypeVar("T", bound="UpdatePtSessionRequest")



@_attrs_define
class UpdatePtSessionRequest:
    

    session_date: datetime.date | None | Unset = UNSET
    """ Ngày tập """
    start_time: None | str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: None | str | Unset = UNSET
    """ Giờ kết thúc """
    session_type: UpdatePtSessionRequestSessionType | Unset = UNSET
    """ Loại buổi: `PERSONAL` cá nhân, `GROUP` nhóm, `CONSULTATION` tư vấn """
    members: list[PtSessionMemberRequest] | None | Unset = UNSET
    """ Danh sách hội viên """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    pt_user_id: None | Unset | UUID = UNSET
    """ Id tài khoản huấn luyện viên """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pt_session_member_request import PtSessionMemberRequest # noqa: PLC0415
        session_date: None | str | Unset
        if isinstance(self.session_date, Unset):
            session_date = UNSET
        elif isinstance(self.session_date, datetime.date):
            session_date = self.session_date.isoformat()
        else:
            session_date = self.session_date

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        session_type: str | Unset = UNSET
        if not isinstance(self.session_type, Unset):
            session_type = self.session_type


        members: list[dict[str, Any]] | None | Unset
        if isinstance(self.members, Unset):
            members = UNSET
        elif isinstance(self.members, list):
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

        pt_user_id: None | str | Unset
        if isinstance(self.pt_user_id, Unset):
            pt_user_id = UNSET
        elif isinstance(self.pt_user_id, UUID):
            pt_user_id = str(self.pt_user_id)
        else:
            pt_user_id = self.pt_user_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if session_date is not UNSET:
            field_dict["sessionDate"] = session_date
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if session_type is not UNSET:
            field_dict["sessionType"] = session_type
        if members is not UNSET:
            field_dict["members"] = members
        if notes is not UNSET:
            field_dict["notes"] = notes
        if pt_user_id is not UNSET:
            field_dict["ptUserId"] = pt_user_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pt_session_member_request import PtSessionMemberRequest # noqa: PLC0415
        d = dict(src_dict)
        def _parse_session_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                session_date_type_0 = datetime.date.fromisoformat(data)



                return session_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        session_date = _parse_session_date(d.pop("sessionDate", UNSET))


        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))


        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))


        _session_type = d.pop("sessionType", UNSET)
        session_type: UpdatePtSessionRequestSessionType | Unset
        if isinstance(_session_type,  Unset):
            session_type = UNSET
        else:
            session_type = check_update_pt_session_request_session_type(_session_type)




        def _parse_members(data: object) -> list[PtSessionMemberRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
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
            return cast(list[PtSessionMemberRequest] | None | Unset, data)

        members = _parse_members(d.pop("members", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_pt_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pt_user_id_type_0 = UUID(data)



                return pt_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pt_user_id = _parse_pt_user_id(d.pop("ptUserId", UNSET))


        update_pt_session_request = cls(
            session_date=session_date,
            start_time=start_time,
            end_time=end_time,
            session_type=session_type,
            members=members,
            notes=notes,
            pt_user_id=pt_user_id,
        )

        return update_pt_session_request

