from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ExerciseCategoryDto")



@_attrs_define
class ExerciseCategoryDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    sort_order: int
    """ Thứ tự hiển thị """
    is_library: bool
    """ `true` khi là danh mục có sẵn của NextX """
    icon: None | str | Unset = UNSET
    """ Biểu tượng """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        sort_order = self.sort_order

        is_library = self.is_library

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "sortOrder": sort_order,
            "isLibrary": is_library,
        })
        if icon is not UNSET:
            field_dict["icon"] = icon

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        sort_order = d.pop("sortOrder")

        is_library = d.pop("isLibrary")

        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))


        exercise_category_dto = cls(
            id=id,
            name=name,
            sort_order=sort_order,
            is_library=is_library,
            icon=icon,
        )

        return exercise_category_dto

