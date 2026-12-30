from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TagQuickBarDto")



@_attrs_define
class TagQuickBarDto:
    

    tag_ids: list[UUID] | None | Unset = UNSET
    """ Id các nhãn """
    is_default: bool | Unset = UNSET
    """ Là mặc định """





    def to_dict(self) -> dict[str, Any]:
        tag_ids: list[str] | None | Unset
        if isinstance(self.tag_ids, Unset):
            tag_ids = UNSET
        elif isinstance(self.tag_ids, list):
            tag_ids = []
            for tag_ids_type_0_item_data in self.tag_ids:
                tag_ids_type_0_item = str(tag_ids_type_0_item_data)
                tag_ids.append(tag_ids_type_0_item)


        else:
            tag_ids = self.tag_ids

        is_default = self.is_default


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if tag_ids is not UNSET:
            field_dict["tagIds"] = tag_ids
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_tag_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tag_ids_type_0 = []
                _tag_ids_type_0 = data
                for tag_ids_type_0_item_data in (_tag_ids_type_0):
                    tag_ids_type_0_item = UUID(tag_ids_type_0_item_data)



                    tag_ids_type_0.append(tag_ids_type_0_item)

                return tag_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        tag_ids = _parse_tag_ids(d.pop("tagIds", UNSET))


        is_default = d.pop("isDefault", UNSET)

        tag_quick_bar_dto = cls(
            tag_ids=tag_ids,
            is_default=is_default,
        )

        return tag_quick_bar_dto

