from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AddTicketNoteRequest")



@_attrs_define
class AddTicketNoteRequest:
    

    content: None | str
    """ Nội dung """
    is_internal: bool | Unset = UNSET
    """ Nội bộ, khách không thấy """





    def to_dict(self) -> dict[str, Any]:
        content: None | str
        content = self.content

        is_internal = self.is_internal


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "content": content,
        })
        if is_internal is not UNSET:
            field_dict["isInternal"] = is_internal

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_content(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        content = _parse_content(d.pop("content"))


        is_internal = d.pop("isInternal", UNSET)

        add_ticket_note_request = cls(
            content=content,
            is_internal=is_internal,
        )

        return add_ticket_note_request

