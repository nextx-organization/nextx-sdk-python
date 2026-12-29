from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="LeadInteractionSummaryDto")



@_attrs_define
class LeadInteractionSummaryDto:
    

    contacts: int | Unset = UNSET
    """ Các khách hàng """
    stage_changes: int | Unset = UNSET
    """ Các lần đổi bước """
    notes: int | Unset = UNSET
    """ Ghi chú """
    comments: int | Unset = UNSET
    """ Số bình luận """
    automated: int | Unset = UNSET
    projects: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        contacts = self.contacts

        stage_changes = self.stage_changes

        notes = self.notes

        comments = self.comments

        automated = self.automated

        projects = self.projects


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if stage_changes is not UNSET:
            field_dict["stageChanges"] = stage_changes
        if notes is not UNSET:
            field_dict["notes"] = notes
        if comments is not UNSET:
            field_dict["comments"] = comments
        if automated is not UNSET:
            field_dict["automated"] = automated
        if projects is not UNSET:
            field_dict["projects"] = projects

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contacts = d.pop("contacts", UNSET)

        stage_changes = d.pop("stageChanges", UNSET)

        notes = d.pop("notes", UNSET)

        comments = d.pop("comments", UNSET)

        automated = d.pop("automated", UNSET)

        projects = d.pop("projects", UNSET)

        lead_interaction_summary_dto = cls(
            contacts=contacts,
            stage_changes=stage_changes,
            notes=notes,
            comments=comments,
            automated=automated,
            projects=projects,
        )

        return lead_interaction_summary_dto

