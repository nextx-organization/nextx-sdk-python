from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ClassTimeSlotDto")



@_attrs_define
class ClassTimeSlotDto:
    

    day_of_week: int
    """ Thứ trong tuần """
    start_time: str
    """ Giờ bắt đầu """
    end_time: str
    """ Giờ kết thúc """
    room_id: None | Unset | UUID = UNSET
    """ Id phòng """
    room_layout_id: None | Unset | UUID = UNSET
    """ Id sơ đồ phòng """
    room_name: None | str | Unset = UNSET
    """ Tên phòng """





    def to_dict(self) -> dict[str, Any]:
        day_of_week = self.day_of_week

        start_time = self.start_time

        end_time = self.end_time

        room_id: None | str | Unset
        if isinstance(self.room_id, Unset):
            room_id = UNSET
        elif isinstance(self.room_id, UUID):
            room_id = str(self.room_id)
        else:
            room_id = self.room_id

        room_layout_id: None | str | Unset
        if isinstance(self.room_layout_id, Unset):
            room_layout_id = UNSET
        elif isinstance(self.room_layout_id, UUID):
            room_layout_id = str(self.room_layout_id)
        else:
            room_layout_id = self.room_layout_id

        room_name: None | str | Unset
        if isinstance(self.room_name, Unset):
            room_name = UNSET
        else:
            room_name = self.room_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "dayOfWeek": day_of_week,
            "startTime": start_time,
            "endTime": end_time,
        })
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if room_layout_id is not UNSET:
            field_dict["roomLayoutId"] = room_layout_id
        if room_name is not UNSET:
            field_dict["roomName"] = room_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day_of_week = d.pop("dayOfWeek")

        start_time = d.pop("startTime")

        end_time = d.pop("endTime")

        def _parse_room_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                room_id_type_0 = UUID(data)



                return room_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        room_id = _parse_room_id(d.pop("roomId", UNSET))


        def _parse_room_layout_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                room_layout_id_type_0 = UUID(data)



                return room_layout_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        room_layout_id = _parse_room_layout_id(d.pop("roomLayoutId", UNSET))


        def _parse_room_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_name = _parse_room_name(d.pop("roomName", UNSET))


        class_time_slot_dto = cls(
            day_of_week=day_of_week,
            start_time=start_time,
            end_time=end_time,
            room_id=room_id,
            room_layout_id=room_layout_id,
            room_name=room_name,
        )

        return class_time_slot_dto

