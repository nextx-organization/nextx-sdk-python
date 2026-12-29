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






T = TypeVar("T", bound="LeadInteractionStaffDto")



@_attrs_define
class LeadInteractionStaffDto:
    

    actor_id: None | Unset | UUID = UNSET
    """ Id người thực hiện """
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    stage_changes: int | Unset = UNSET
    """ Các lần đổi bước """
    notes: int | Unset = UNSET
    """ Ghi chú """
    comments: int | Unset = UNSET
    """ Số bình luận """
    last_at: datetime.datetime | Unset = UNSET
    """ Lần gần nhất """





    def to_dict(self) -> dict[str, Any]:
        actor_id: None | str | Unset
        if isinstance(self.actor_id, Unset):
            actor_id = UNSET
        elif isinstance(self.actor_id, UUID):
            actor_id = str(self.actor_id)
        else:
            actor_id = self.actor_id

        contacts = self.contacts

        stage_changes = self.stage_changes

        notes = self.notes

        comments = self.comments

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if actor_id is not UNSET:
            field_dict["actorId"] = actor_id
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if stage_changes is not UNSET:
            field_dict["stageChanges"] = stage_changes
        if notes is not UNSET:
            field_dict["notes"] = notes
        if comments is not UNSET:
            field_dict["comments"] = comments
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_actor_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                actor_id_type_0 = UUID(data)



                return actor_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        actor_id = _parse_actor_id(d.pop("actorId", UNSET))


        contacts = d.pop("contacts", UNSET)

        stage_changes = d.pop("stageChanges", UNSET)

        notes = d.pop("notes", UNSET)

        comments = d.pop("comments", UNSET)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at,  Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)




        lead_interaction_staff_dto = cls(
            actor_id=actor_id,
            contacts=contacts,
            stage_changes=stage_changes,
            notes=notes,
            comments=comments,
            last_at=last_at,
        )

        return lead_interaction_staff_dto

