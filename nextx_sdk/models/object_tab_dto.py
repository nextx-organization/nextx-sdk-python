from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.object_type_dto import ObjectTypeDto





T = TypeVar("T", bound="ObjectTabDto")



@_attrs_define
class ObjectTabDto:
    

    type_: ObjectTypeDto | Unset = UNSET
    count: int | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.object_type_dto import ObjectTypeDto # noqa: PLC0415
        type_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.to_dict()

        count = self.count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_type_dto import ObjectTypeDto # noqa: PLC0415
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: ObjectTypeDto | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = ObjectTypeDto.from_dict(_type_)




        count = d.pop("count", UNSET)

        object_tab_dto = cls(
            type_=type_,
            count=count,
        )

        return object_tab_dto

