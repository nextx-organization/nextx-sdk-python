from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reason_dto_downtime import check_reason_dto_downtime
from ..models.reason_dto_downtime import ReasonDtoDowntime
from ..models.reason_dto_kind import check_reason_dto_kind
from ..models.reason_dto_kind import ReasonDtoKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ReasonDto")



@_attrs_define
class ReasonDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    kind: ReasonDtoKind | Unset = UNSET
    """ Loại """
    name: None | str | Unset = UNSET
    """ Tên """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    downtime: ReasonDtoDowntime | Unset = UNSET
    """ Loại dừng máy: `BREAKDOWN` hỏng, `PLANNED` có kế hoạch, `OTHER` khác """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        sort_order = self.sort_order

        is_active = self.is_active

        downtime: str | Unset = UNSET
        if not isinstance(self.downtime, Unset):
            downtime = self.downtime



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if downtime is not UNSET:
            field_dict["downtime"] = downtime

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




        _kind = d.pop("kind", UNSET)
        kind: ReasonDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_reason_dto_kind(_kind)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        sort_order = d.pop("sortOrder", UNSET)

        is_active = d.pop("isActive", UNSET)

        _downtime = d.pop("downtime", UNSET)
        downtime: ReasonDtoDowntime | Unset
        if isinstance(_downtime,  Unset):
            downtime = UNSET
        else:
            downtime = check_reason_dto_downtime(_downtime)




        reason_dto = cls(
            id=id,
            kind=kind,
            name=name,
            sort_order=sort_order,
            is_active=is_active,
            downtime=downtime,
        )

        return reason_dto

