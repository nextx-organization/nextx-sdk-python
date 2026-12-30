from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TeamQueueRowDto")



@_attrs_define
class TeamQueueRowDto:
    

    team_id: None | Unset | UUID = UNSET
    """ Id đội """
    team_name: None | str | Unset = UNSET
    """ Tên đội """
    total_members: int | Unset = UNSET
    """ Số người trong đội """
    online_members: int | Unset = UNSET
    """ Số người đang trực tuyến """
    waiting_count: int | Unset = UNSET
    """ Số hội thoại đang chờ nhân viên """
    open_count: int | Unset = UNSET
    """ Số hội thoại đang mở """





    def to_dict(self) -> dict[str, Any]:
        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        elif isinstance(self.team_id, UUID):
            team_id = str(self.team_id)
        else:
            team_id = self.team_id

        team_name: None | str | Unset
        if isinstance(self.team_name, Unset):
            team_name = UNSET
        else:
            team_name = self.team_name

        total_members = self.total_members

        online_members = self.online_members

        waiting_count = self.waiting_count

        open_count = self.open_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if team_id is not UNSET:
            field_dict["teamId"] = team_id
        if team_name is not UNSET:
            field_dict["teamName"] = team_name
        if total_members is not UNSET:
            field_dict["totalMembers"] = total_members
        if online_members is not UNSET:
            field_dict["onlineMembers"] = online_members
        if waiting_count is not UNSET:
            field_dict["waitingCount"] = waiting_count
        if open_count is not UNSET:
            field_dict["openCount"] = open_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_team_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                team_id_type_0 = UUID(data)



                return team_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        team_id = _parse_team_id(d.pop("teamId", UNSET))


        def _parse_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_name = _parse_team_name(d.pop("teamName", UNSET))


        total_members = d.pop("totalMembers", UNSET)

        online_members = d.pop("onlineMembers", UNSET)

        waiting_count = d.pop("waitingCount", UNSET)

        open_count = d.pop("openCount", UNSET)

        team_queue_row_dto = cls(
            team_id=team_id,
            team_name=team_name,
            total_members=total_members,
            online_members=online_members,
            waiting_count=waiting_count,
            open_count=open_count,
        )

        return team_queue_row_dto

