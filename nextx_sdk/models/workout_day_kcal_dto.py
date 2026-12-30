from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="WorkoutDayKcalDto")



@_attrs_define
class WorkoutDayKcalDto:
    

    day_number: int
    """ Ngày thứ mấy trong giáo án hoặc thực đơn """
    kcal: int
    """ Số kcal ước tính """





    def to_dict(self) -> dict[str, Any]:
        day_number = self.day_number

        kcal = self.kcal


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "dayNumber": day_number,
            "kcal": kcal,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day_number = d.pop("dayNumber")

        kcal = d.pop("kcal")

        workout_day_kcal_dto = cls(
            day_number=day_number,
            kcal=kcal,
        )

        return workout_day_kcal_dto

