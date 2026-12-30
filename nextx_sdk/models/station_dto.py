from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StationDto")



@_attrs_define
class StationDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    warn_todo_minutes: int | Unset = UNSET
    """ Cảnh báo khi món chờ làm quá số phút này """
    warn_doing_minutes: int | Unset = UNSET
    """ Cảnh báo khi món đang làm quá số phút này """
    sort: int | Unset = UNSET
    """ Thứ tự hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        warn_todo_minutes = self.warn_todo_minutes

        warn_doing_minutes = self.warn_doing_minutes

        sort = self.sort


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if warn_todo_minutes is not UNSET:
            field_dict["warnTodoMinutes"] = warn_todo_minutes
        if warn_doing_minutes is not UNSET:
            field_dict["warnDoingMinutes"] = warn_doing_minutes
        if sort is not UNSET:
            field_dict["sort"] = sort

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


        warn_todo_minutes = d.pop("warnTodoMinutes", UNSET)

        warn_doing_minutes = d.pop("warnDoingMinutes", UNSET)

        sort = d.pop("sort", UNSET)

        station_dto = cls(
            id=id,
            name=name,
            warn_todo_minutes=warn_todo_minutes,
            warn_doing_minutes=warn_doing_minutes,
            sort=sort,
        )

        return station_dto

