from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="AddContactTagRequest")



@_attrs_define
class AddContactTagRequest:
    

    tag_id: UUID
    """ Id nhãn """





    def to_dict(self) -> dict[str, Any]:
        tag_id = str(self.tag_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "tagId": tag_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tag_id = UUID(d.pop("tagId"))




        add_contact_tag_request = cls(
            tag_id=tag_id,
        )

        return add_contact_tag_request

