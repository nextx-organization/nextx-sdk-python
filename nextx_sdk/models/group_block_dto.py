from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="GroupBlockDto")



@_attrs_define
class GroupBlockDto:
    

    kind_id: UUID | Unset = UNSET
    """ Id loại phòng """
    rooms: int | Unset = UNSET
    """ Số phòng giữ """
    rate: float | Unset = UNSET
    """ Giá mỗi đêm, VND """
    picked_up: int | Unset = UNSET
    """ Số phòng đã đặt """





    def to_dict(self) -> dict[str, Any]:
        kind_id: str | Unset = UNSET
        if not isinstance(self.kind_id, Unset):
            kind_id = str(self.kind_id)

        rooms = self.rooms

        rate = self.rate

        picked_up = self.picked_up


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kind_id is not UNSET:
            field_dict["kindId"] = kind_id
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if rate is not UNSET:
            field_dict["rate"] = rate
        if picked_up is not UNSET:
            field_dict["pickedUp"] = picked_up

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind_id = d.pop("kindId", UNSET)
        kind_id: UUID | Unset
        if isinstance(_kind_id,  Unset):
            kind_id = UNSET
        else:
            kind_id = UUID(_kind_id)




        rooms = d.pop("rooms", UNSET)

        rate = d.pop("rate", UNSET)

        picked_up = d.pop("pickedUp", UNSET)

        group_block_dto = cls(
            kind_id=kind_id,
            rooms=rooms,
            rate=rate,
            picked_up=picked_up,
        )

        return group_block_dto

