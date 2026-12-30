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






T = TypeVar("T", bound="ContactSystemInfoDto")



@_attrs_define
class ContactSystemInfoDto:
    

    origin: None | str | Unset = UNSET
    """ Nguồn gốc """
    team_id: None | Unset | UUID = UNSET
    """ Id đội """
    team_name: None | str | Unset = UNSET
    """ Tên đội """
    recall_count: int | Unset = UNSET
    """ Số lần bị thu hồi """
    recall_due_at: datetime.datetime | None | Unset = UNSET
    """ Sẽ bị thu hồi lúc """





    def to_dict(self) -> dict[str, Any]:
        origin: None | str | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        else:
            origin = self.origin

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

        recall_count = self.recall_count

        recall_due_at: None | str | Unset
        if isinstance(self.recall_due_at, Unset):
            recall_due_at = UNSET
        elif isinstance(self.recall_due_at, datetime.datetime):
            recall_due_at = self.recall_due_at.isoformat()
        else:
            recall_due_at = self.recall_due_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if origin is not UNSET:
            field_dict["origin"] = origin
        if team_id is not UNSET:
            field_dict["teamId"] = team_id
        if team_name is not UNSET:
            field_dict["teamName"] = team_name
        if recall_count is not UNSET:
            field_dict["recallCount"] = recall_count
        if recall_due_at is not UNSET:
            field_dict["recallDueAt"] = recall_due_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_origin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin = _parse_origin(d.pop("origin", UNSET))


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


        recall_count = d.pop("recallCount", UNSET)

        def _parse_recall_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recall_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return recall_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        recall_due_at = _parse_recall_due_at(d.pop("recallDueAt", UNSET))


        contact_system_info_dto = cls(
            origin=origin,
            team_id=team_id,
            team_name=team_name,
            recall_count=recall_count,
            recall_due_at=recall_due_at,
        )

        return contact_system_info_dto

