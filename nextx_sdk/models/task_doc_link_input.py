from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TaskDocLinkInput")



@_attrs_define
class TaskDocLinkInput:
    

    doc_node_id: UUID
    """ Id tài liệu trong mục Tài liệu """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        doc_node_id = str(self.doc_node_id)

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "docNodeId": doc_node_id,
        })
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        doc_node_id = UUID(d.pop("docNodeId"))




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        task_doc_link_input = cls(
            doc_node_id=doc_node_id,
            note=note,
        )

        return task_doc_link_input

