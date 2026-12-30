from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DepartmentDto")



@_attrs_define
class DepartmentDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    is_active: bool
    """ Đang dùng """
    sort_order: int
    """ Thứ tự hiển thị """
    staff_count: int
    """ Số nhân viên """
    code: None | str | Unset = UNSET
    """ Mã """
    description: None | str | Unset = UNSET
    """ Mô tả """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        is_active = self.is_active

        sort_order = self.sort_order

        staff_count = self.staff_count

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "isActive": is_active,
            "sortOrder": sort_order,
            "staffCount": staff_count,
        })
        if code is not UNSET:
            field_dict["code"] = code
        if description is not UNSET:
            field_dict["description"] = description
        if color is not UNSET:
            field_dict["color"] = color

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


        is_active = d.pop("isActive")

        sort_order = d.pop("sortOrder")

        staff_count = d.pop("staffCount")

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        department_dto = cls(
            id=id,
            name=name,
            is_active=is_active,
            sort_order=sort_order,
            staff_count=staff_count,
            code=code,
            description=description,
            color=color,
        )

        return department_dto

