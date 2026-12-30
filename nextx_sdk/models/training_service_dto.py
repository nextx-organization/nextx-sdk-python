from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TrainingServiceDto")



@_attrs_define
class TrainingServiceDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    applicable_package_types: list[str] | None
    """ Loại gói áp dụng, trống là mọi loại """
    is_active: bool
    """ Đang dùng """
    sort_order: int
    """ Thứ tự hiển thị """
    description: None | str | Unset = UNSET
    """ Mô tả """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        applicable_package_types: list[str] | None
        if isinstance(self.applicable_package_types, list):
            applicable_package_types = self.applicable_package_types


        else:
            applicable_package_types = self.applicable_package_types

        is_active = self.is_active

        sort_order = self.sort_order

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
            "applicablePackageTypes": applicable_package_types,
            "isActive": is_active,
            "sortOrder": sort_order,
        })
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


        def _parse_applicable_package_types(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_package_types_type_0 = cast(list[str], data)

                return applicable_package_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        applicable_package_types = _parse_applicable_package_types(d.pop("applicablePackageTypes"))


        is_active = d.pop("isActive")

        sort_order = d.pop("sortOrder")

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


        training_service_dto = cls(
            id=id,
            name=name,
            applicable_package_types=applicable_package_types,
            is_active=is_active,
            sort_order=sort_order,
            description=description,
            color=color,
        )

        return training_service_dto

