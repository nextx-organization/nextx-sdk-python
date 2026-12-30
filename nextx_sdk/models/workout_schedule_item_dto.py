from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WorkoutScheduleItemDto")



@_attrs_define
class WorkoutScheduleItemDto:
    

    id: UUID
    """ Id bản ghi """
    day_of_week: None | str
    """ Thứ trong tuần """
    day_number: int
    """ Ngày thứ mấy trong giáo án hoặc thực đơn """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        day_of_week: None | str
        day_of_week = self.day_of_week

        day_number = self.day_number


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "dayOfWeek": day_of_week,
            "dayNumber": day_number,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_day_of_week(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        day_of_week = _parse_day_of_week(d.pop("dayOfWeek"))


        day_number = d.pop("dayNumber")

        workout_schedule_item_dto = cls(
            id=id,
            day_of_week=day_of_week,
            day_number=day_number,
        )

        return workout_schedule_item_dto

