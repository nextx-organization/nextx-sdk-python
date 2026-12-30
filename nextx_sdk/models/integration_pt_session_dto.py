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
  from ..models.integration_pt_session_member_dto import IntegrationPtSessionMemberDto





T = TypeVar("T", bound="IntegrationPtSessionDto")



@_attrs_define
class IntegrationPtSessionDto:
    

    id: UUID
    """ Id bản ghi """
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
    branch_id: UUID
    """ Id chi nhánh """
    members: list[IntegrationPtSessionMemberDto] | None
    """ Danh sách hội viên """
    trainer_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên """
    trainer_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_pt_session_member_dto import IntegrationPtSessionMemberDto # noqa: PLC0415
        id = str(self.id)

        session_date = self.session_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        session_type: None | str
        session_type = self.session_type

        status: None | str
        status = self.status

        branch_id = str(self.branch_id)

        members: list[dict[str, Any]] | None
        if isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item = members_type_0_item_data.to_dict()
                members.append(members_type_0_item)


        else:
            members = self.members

        trainer_id: None | str | Unset
        if isinstance(self.trainer_id, Unset):
            trainer_id = UNSET
        elif isinstance(self.trainer_id, UUID):
            trainer_id = str(self.trainer_id)
        else:
            trainer_id = self.trainer_id

        trainer_name: None | str | Unset
        if isinstance(self.trainer_name, Unset):
            trainer_name = UNSET
        else:
            trainer_name = self.trainer_name

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "sessionDate": session_date,
            "startTime": start_time,
            "endTime": end_time,
            "sessionType": session_type,
            "status": status,
            "branchId": branch_id,
            "members": members,
        })
        if trainer_id is not UNSET:
            field_dict["trainerId"] = trainer_id
        if trainer_name is not UNSET:
            field_dict["trainerName"] = trainer_name
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_pt_session_member_dto import IntegrationPtSessionMemberDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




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


        branch_id = UUID(d.pop("branchId"))




        def _parse_members(data: object) -> list[IntegrationPtSessionMemberDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in (_members_type_0):
                    members_type_0_item = IntegrationPtSessionMemberDto.from_dict(members_type_0_item_data)



                    members_type_0.append(members_type_0_item)

                return members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IntegrationPtSessionMemberDto] | None, data)

        members = _parse_members(d.pop("members"))


        def _parse_trainer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trainer_id_type_0 = UUID(data)



                return trainer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        trainer_id = _parse_trainer_id(d.pop("trainerId", UNSET))


        def _parse_trainer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trainer_name = _parse_trainer_name(d.pop("trainerName", UNSET))


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        integration_pt_session_dto = cls(
            id=id,
            session_date=session_date,
            start_time=start_time,
            end_time=end_time,
            session_type=session_type,
            status=status,
            branch_id=branch_id,
            members=members,
            trainer_id=trainer_id,
            trainer_name=trainer_name,
            branch_code=branch_code,
        )

        return integration_pt_session_dto

