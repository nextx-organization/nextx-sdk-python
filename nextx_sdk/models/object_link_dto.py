from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.object_link_dto_target_type import check_object_link_dto_target_type
from ..models.object_link_dto_target_type import ObjectLinkDtoTargetType
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ObjectLinkDto")



@_attrs_define
class ObjectLinkDto:
    

    target_type: ObjectLinkDtoTargetType
    """ Loại bản ghi đích """
    target_id: UUID
    """ Id bản ghi đích """





    def to_dict(self) -> dict[str, Any]:
        target_type: str = self.target_type

        target_id = str(self.target_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "targetType": target_type,
            "targetId": target_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target_type = check_object_link_dto_target_type(d.pop("targetType"))




        target_id = UUID(d.pop("targetId"))




        object_link_dto = cls(
            target_type=target_type,
            target_id=target_id,
        )

        return object_link_dto

