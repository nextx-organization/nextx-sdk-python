from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="ShiftSegmentDto")



@_attrs_define
class ShiftSegmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        start_time = self.start_time

        end_time = self.end_time

        sort_order = self.sort_order


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order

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




        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        sort_order = d.pop("sortOrder", UNSET)

        shift_segment_dto = cls(
            id=id,
            start_time=start_time,
            end_time=end_time,
            sort_order=sort_order,
        )

        return shift_segment_dto

