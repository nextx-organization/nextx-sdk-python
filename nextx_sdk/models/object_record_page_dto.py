from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.object_record_dto import ObjectRecordDto
  from ..models.object_type_dto import ObjectTypeDto





T = TypeVar("T", bound="ObjectRecordPageDto")



@_attrs_define
class ObjectRecordPageDto:
    

    items: list[ObjectRecordDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    total: int | Unset = UNSET
    """ Tổng cộng """
    type_: ObjectTypeDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.object_record_dto import ObjectRecordDto # noqa: PLC0415
        from ..models.object_type_dto import ObjectTypeDto # noqa: PLC0415
        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        total = self.total

        type_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if total is not UNSET:
            field_dict["total"] = total
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_record_dto import ObjectRecordDto # noqa: PLC0415
        from ..models.object_type_dto import ObjectTypeDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[ObjectRecordDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = ObjectRecordDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ObjectRecordDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        total = d.pop("total", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: ObjectTypeDto | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = ObjectTypeDto.from_dict(_type_)




        object_record_page_dto = cls(
            items=items,
            total=total,
            type_=type_,
        )

        return object_record_page_dto

