from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="UpdateCallNotesRequest")



@_attrs_define
class UpdateCallNotesRequest:
    

    notes: None | str
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        notes: None | str
        notes = self.notes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "notes": notes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))


        update_call_notes_request = cls(
            notes=notes,
        )

        return update_call_notes_request

