from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lead_note_author_dto import LeadNoteAuthorDto





T = TypeVar("T", bound="LeadNotesDto")



@_attrs_define
class LeadNotesDto:
    

    notes: int | Unset = UNSET
    """ Ghi chú """
    comments: int | Unset = UNSET
    """ Số bình luận """
    noted_contacts: int | Unset = UNSET
    """ Số khách có ghi chú """
    commented_contacts: int | Unset = UNSET
    """ Số khách có bình luận """
    authors: list[LeadNoteAuthorDto] | None | Unset = UNSET
    """ Những người viết """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_note_author_dto import LeadNoteAuthorDto # noqa: PLC0415
        notes = self.notes

        comments = self.comments

        noted_contacts = self.noted_contacts

        commented_contacts = self.commented_contacts

        authors: list[dict[str, Any]] | None | Unset
        if isinstance(self.authors, Unset):
            authors = UNSET
        elif isinstance(self.authors, list):
            authors = []
            for authors_type_0_item_data in self.authors:
                authors_type_0_item = authors_type_0_item_data.to_dict()
                authors.append(authors_type_0_item)


        else:
            authors = self.authors


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if notes is not UNSET:
            field_dict["notes"] = notes
        if comments is not UNSET:
            field_dict["comments"] = comments
        if noted_contacts is not UNSET:
            field_dict["notedContacts"] = noted_contacts
        if commented_contacts is not UNSET:
            field_dict["commentedContacts"] = commented_contacts
        if authors is not UNSET:
            field_dict["authors"] = authors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_note_author_dto import LeadNoteAuthorDto # noqa: PLC0415
        d = dict(src_dict)
        notes = d.pop("notes", UNSET)

        comments = d.pop("comments", UNSET)

        noted_contacts = d.pop("notedContacts", UNSET)

        commented_contacts = d.pop("commentedContacts", UNSET)

        def _parse_authors(data: object) -> list[LeadNoteAuthorDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                authors_type_0 = []
                _authors_type_0 = data
                for authors_type_0_item_data in (_authors_type_0):
                    authors_type_0_item = LeadNoteAuthorDto.from_dict(authors_type_0_item_data)



                    authors_type_0.append(authors_type_0_item)

                return authors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadNoteAuthorDto] | None | Unset, data)

        authors = _parse_authors(d.pop("authors", UNSET))


        lead_notes_dto = cls(
            notes=notes,
            comments=comments,
            noted_contacts=noted_contacts,
            commented_contacts=commented_contacts,
            authors=authors,
        )

        return lead_notes_dto

