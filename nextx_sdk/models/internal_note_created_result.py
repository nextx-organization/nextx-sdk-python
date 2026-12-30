from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="InternalNoteCreatedResult")



@_attrs_define
class InternalNoteCreatedResult:
    

    note_id: UUID | Unset = UNSET
    """ Id ghi chú """





    def to_dict(self) -> dict[str, Any]:
        note_id: str | Unset = UNSET
        if not isinstance(self.note_id, Unset):
            note_id = str(self.note_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if note_id is not UNSET:
            field_dict["noteId"] = note_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _note_id = d.pop("noteId", UNSET)
        note_id: UUID | Unset
        if isinstance(_note_id,  Unset):
            note_id = UNSET
        else:
            note_id = UUID(_note_id)




        internal_note_created_result = cls(
            note_id=note_id,
        )

        return internal_note_created_result

