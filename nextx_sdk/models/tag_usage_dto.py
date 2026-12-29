from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="TagUsageDto")



@_attrs_define
class TagUsageDto:
    

    tag_id: UUID | Unset = UNSET
    """ Id nhãn """
    contact_count: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        tag_id: str | Unset = UNSET
        if not isinstance(self.tag_id, Unset):
            tag_id = str(self.tag_id)

        contact_count = self.contact_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if tag_id is not UNSET:
            field_dict["tagId"] = tag_id
        if contact_count is not UNSET:
            field_dict["contactCount"] = contact_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _tag_id = d.pop("tagId", UNSET)
        tag_id: UUID | Unset
        if isinstance(_tag_id,  Unset):
            tag_id = UNSET
        else:
            tag_id = UUID(_tag_id)




        contact_count = d.pop("contactCount", UNSET)

        tag_usage_dto = cls(
            tag_id=tag_id,
            contact_count=contact_count,
        )

        return tag_usage_dto

