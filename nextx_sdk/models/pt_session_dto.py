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
  from ..models.pt_session_member_dto import PtSessionMemberDto





T = TypeVar("T", bound="PtSessionDto")



@_attrs_define
class PtSessionDto:
    

    id: UUID
    """ Id bản ghi """
    branch_id: UUID
    """ Id chi nhánh """
    branch_name: None | str
    """ Tên chi nhánh """
    session_date: datetime.date
    """ Ngày tập """
    start_time: str
    """ Giờ bắt đầu """
    end_time: str
    """ Giờ kết thúc """
    session_type: None | str
    """ Loại buổi: `PERSONAL` cá nhân, `GROUP` nhóm, `CONSULTATION` tư vấn """
    status: None | str
    """ Trạng thái """
    members: list[PtSessionMemberDto] | None
    """ Danh sách hội viên """
    open_required: bool
    pt_user_id: None | Unset | UUID = UNSET
    """ Id tài khoản huấn luyện viên """
    pt_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    timeslot_id: None | Unset | UUID = UNSET
    """ Id khung giờ """
    timeslot_label: None | str | Unset = UNSET
    """ Tên khung giờ """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    batch_id: None | Unset | UUID = UNSET
    """ Id lô """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    opened_at: datetime.datetime | None | Unset = UNSET
    """ Mở lúc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pt_session_member_dto import PtSessionMemberDto # noqa: PLC0415
        id = str(self.id)

        branch_id = str(self.branch_id)

        branch_name: None | str
        branch_name = self.branch_name

        session_date = self.session_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        session_type: None | str
        session_type = self.session_type

        status: None | str
        status = self.status

        members: list[dict[str, Any]] | None
        if isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item = members_type_0_item_data.to_dict()
                members.append(members_type_0_item)


        else:
            members = self.members

        open_required = self.open_required

        pt_user_id: None | str | Unset
        if isinstance(self.pt_user_id, Unset):
            pt_user_id = UNSET
        elif isinstance(self.pt_user_id, UUID):
            pt_user_id = str(self.pt_user_id)
        else:
            pt_user_id = self.pt_user_id

        pt_name: None | str | Unset
        if isinstance(self.pt_name, Unset):
            pt_name = UNSET
        else:
            pt_name = self.pt_name

        timeslot_id: None | str | Unset
        if isinstance(self.timeslot_id, Unset):
            timeslot_id = UNSET
        elif isinstance(self.timeslot_id, UUID):
            timeslot_id = str(self.timeslot_id)
        else:
            timeslot_id = self.timeslot_id

        timeslot_label: None | str | Unset
        if isinstance(self.timeslot_label, Unset):
            timeslot_label = UNSET
        else:
            timeslot_label = self.timeslot_label

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        batch_id: None | str | Unset
        if isinstance(self.batch_id, Unset):
            batch_id = UNSET
        elif isinstance(self.batch_id, UUID):
            batch_id = str(self.batch_id)
        else:
            batch_id = self.batch_id

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        opened_at: None | str | Unset
        if isinstance(self.opened_at, Unset):
            opened_at = UNSET
        elif isinstance(self.opened_at, datetime.datetime):
            opened_at = self.opened_at.isoformat()
        else:
            opened_at = self.opened_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "branchId": branch_id,
            "branchName": branch_name,
            "sessionDate": session_date,
            "startTime": start_time,
            "endTime": end_time,
            "sessionType": session_type,
            "status": status,
            "members": members,
            "openRequired": open_required,
        })
        if pt_user_id is not UNSET:
            field_dict["ptUserId"] = pt_user_id
        if pt_name is not UNSET:
            field_dict["ptName"] = pt_name
        if timeslot_id is not UNSET:
            field_dict["timeslotId"] = timeslot_id
        if timeslot_label is not UNSET:
            field_dict["timeslotLabel"] = timeslot_label
        if notes is not UNSET:
            field_dict["notes"] = notes
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if batch_id is not UNSET:
            field_dict["batchId"] = batch_id
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if opened_at is not UNSET:
            field_dict["openedAt"] = opened_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pt_session_member_dto import PtSessionMemberDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        branch_id = UUID(d.pop("branchId"))




        def _parse_branch_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        branch_name = _parse_branch_name(d.pop("branchName"))


        session_date = datetime.date.fromisoformat(d.pop("sessionDate"))




        start_time = d.pop("startTime")

        end_time = d.pop("endTime")

        def _parse_session_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        session_type = _parse_session_type(d.pop("sessionType"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_members(data: object) -> list[PtSessionMemberDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in (_members_type_0):
                    members_type_0_item = PtSessionMemberDto.from_dict(members_type_0_item_data)



                    members_type_0.append(members_type_0_item)

                return members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PtSessionMemberDto] | None, data)

        members = _parse_members(d.pop("members"))


        open_required = d.pop("openRequired")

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


        def _parse_pt_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_name = _parse_pt_name(d.pop("ptName", UNSET))


        def _parse_timeslot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timeslot_id_type_0 = UUID(data)



                return timeslot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        timeslot_id = _parse_timeslot_id(d.pop("timeslotId", UNSET))


        def _parse_timeslot_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timeslot_label = _parse_timeslot_label(d.pop("timeslotLabel", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        def _parse_batch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                batch_id_type_0 = UUID(data)



                return batch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        batch_id = _parse_batch_id(d.pop("batchId", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        def _parse_opened_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opened_at_type_0 = datetime.datetime.fromisoformat(data)



                return opened_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        opened_at = _parse_opened_at(d.pop("openedAt", UNSET))


        pt_session_dto = cls(
            id=id,
            branch_id=branch_id,
            branch_name=branch_name,
            session_date=session_date,
            start_time=start_time,
            end_time=end_time,
            session_type=session_type,
            status=status,
            members=members,
            open_required=open_required,
            pt_user_id=pt_user_id,
            pt_name=pt_name,
            timeslot_id=timeslot_id,
            timeslot_label=timeslot_label,
            notes=notes,
            completed_at=completed_at,
            batch_id=batch_id,
            cancel_reason=cancel_reason,
            opened_at=opened_at,
        )

        return pt_session_dto

