from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="VisitTypeDto")



@_attrs_define
class VisitTypeDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    deducts_session: bool | Unset = UNSET
    """ `true` khi loại lịch này trừ buổi trong gói """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        deducts_session = self.deducts_session

        sort_order = self.sort_order

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if color is not UNSET:
            field_dict["color"] = color
        if deducts_session is not UNSET:
            field_dict["deductsSession"] = deducts_session
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        deducts_session = d.pop("deductsSession", UNSET)

        sort_order = d.pop("sortOrder", UNSET)

        is_active = d.pop("isActive", UNSET)

        visit_type_dto = cls(
            id=id,
            name=name,
            color=color,
            deducts_session=deducts_session,
            sort_order=sort_order,
            is_active=is_active,
        )

        return visit_type_dto

