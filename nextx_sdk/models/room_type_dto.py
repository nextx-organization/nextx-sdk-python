from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="RoomTypeDto")



@_attrs_define
class RoomTypeDto:
    

    kind_id: UUID | Unset = UNSET
    """ Id loại phòng """
    capacity: int | Unset = UNSET
    """ Số khách tối đa """
    night_rate: float | Unset = UNSET
    """ Giá mỗi đêm, VND """
    hourly_first_rate: float | Unset = UNSET
    """ Giá giờ đầu, VND """
    hourly_next_rate: float | Unset = UNSET
    """ Giá mỗi giờ tiếp theo, VND """
    day_rate: float | Unset = UNSET
    """ Giá thuê ban ngày, VND """
    extra_adult_rate: float | Unset = UNSET
    """ Phụ thu mỗi người lớn thêm, VND """
    rooms: int | Unset = UNSET
    """ Số phòng """
    configured: bool | Unset = UNSET
    """ `false` khi loại phòng chưa đặt giá """





    def to_dict(self) -> dict[str, Any]:
        kind_id: str | Unset = UNSET
        if not isinstance(self.kind_id, Unset):
            kind_id = str(self.kind_id)

        capacity = self.capacity

        night_rate = self.night_rate

        hourly_first_rate = self.hourly_first_rate

        hourly_next_rate = self.hourly_next_rate

        day_rate = self.day_rate

        extra_adult_rate = self.extra_adult_rate

        rooms = self.rooms

        configured = self.configured


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kind_id is not UNSET:
            field_dict["kindId"] = kind_id
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if night_rate is not UNSET:
            field_dict["nightRate"] = night_rate
        if hourly_first_rate is not UNSET:
            field_dict["hourlyFirstRate"] = hourly_first_rate
        if hourly_next_rate is not UNSET:
            field_dict["hourlyNextRate"] = hourly_next_rate
        if day_rate is not UNSET:
            field_dict["dayRate"] = day_rate
        if extra_adult_rate is not UNSET:
            field_dict["extraAdultRate"] = extra_adult_rate
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if configured is not UNSET:
            field_dict["configured"] = configured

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




        capacity = d.pop("capacity", UNSET)

        night_rate = d.pop("nightRate", UNSET)

        hourly_first_rate = d.pop("hourlyFirstRate", UNSET)

        hourly_next_rate = d.pop("hourlyNextRate", UNSET)

        day_rate = d.pop("dayRate", UNSET)

        extra_adult_rate = d.pop("extraAdultRate", UNSET)

        rooms = d.pop("rooms", UNSET)

        configured = d.pop("configured", UNSET)

        room_type_dto = cls(
            kind_id=kind_id,
            capacity=capacity,
            night_rate=night_rate,
            hourly_first_rate=hourly_first_rate,
            hourly_next_rate=hourly_next_rate,
            day_rate=day_rate,
            extra_adult_rate=extra_adult_rate,
            rooms=rooms,
            configured=configured,
        )

        return room_type_dto

