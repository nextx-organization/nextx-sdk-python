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






T = TypeVar("T", bound="LeadNoteAuthorDto")



@_attrs_define
class LeadNoteAuthorDto:
    

    author_id: UUID | Unset = UNSET
    """ Id người viết """
    notes: int | Unset = UNSET
    """ Ghi chú """
    comments: int | Unset = UNSET
    """ Số bình luận """
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    last_at: datetime.datetime | Unset = UNSET
    """ Lần gần nhất """





    def to_dict(self) -> dict[str, Any]:
        author_id: str | Unset = UNSET
        if not isinstance(self.author_id, Unset):
            author_id = str(self.author_id)

        notes = self.notes

        comments = self.comments

        contacts = self.contacts

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if author_id is not UNSET:
            field_dict["authorId"] = author_id
        if notes is not UNSET:
            field_dict["notes"] = notes
        if comments is not UNSET:
            field_dict["comments"] = comments
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _author_id = d.pop("authorId", UNSET)
        author_id: UUID | Unset
        if isinstance(_author_id,  Unset):
            author_id = UNSET
        else:
            author_id = UUID(_author_id)




        notes = d.pop("notes", UNSET)

        comments = d.pop("comments", UNSET)

        contacts = d.pop("contacts", UNSET)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at,  Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)




        lead_note_author_dto = cls(
            author_id=author_id,
            notes=notes,
            comments=comments,
            contacts=contacts,
            last_at=last_at,
        )

        return lead_note_author_dto

