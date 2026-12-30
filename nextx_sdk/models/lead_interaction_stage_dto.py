from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="LeadInteractionStageDto")



@_attrs_define
class LeadInteractionStageDto:
    

    status_id: None | Unset | UUID = UNSET
    """ Id trạng thái """
    unknown: bool | Unset = UNSET
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    stage_changes: int | Unset = UNSET
    """ Các lần đổi bước """
    notes: int | Unset = UNSET
    """ Ghi chú """
    comments: int | Unset = UNSET
    """ Số bình luận """





    def to_dict(self) -> dict[str, Any]:
        status_id: None | str | Unset
        if isinstance(self.status_id, Unset):
            status_id = UNSET
        elif isinstance(self.status_id, UUID):
            status_id = str(self.status_id)
        else:
            status_id = self.status_id

        unknown = self.unknown

        contacts = self.contacts

        stage_changes = self.stage_changes

        notes = self.notes

        comments = self.comments


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if status_id is not UNSET:
            field_dict["statusId"] = status_id
        if unknown is not UNSET:
            field_dict["unknown"] = unknown
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if stage_changes is not UNSET:
            field_dict["stageChanges"] = stage_changes
        if notes is not UNSET:
            field_dict["notes"] = notes
        if comments is not UNSET:
            field_dict["comments"] = comments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_id_type_0 = UUID(data)



                return status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        status_id = _parse_status_id(d.pop("statusId", UNSET))


        unknown = d.pop("unknown", UNSET)

        contacts = d.pop("contacts", UNSET)

        stage_changes = d.pop("stageChanges", UNSET)

        notes = d.pop("notes", UNSET)

        comments = d.pop("comments", UNSET)

        lead_interaction_stage_dto = cls(
            status_id=status_id,
            unknown=unknown,
            contacts=contacts,
            stage_changes=stage_changes,
            notes=notes,
            comments=comments,
        )

        return lead_interaction_stage_dto

