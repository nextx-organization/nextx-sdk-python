from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CareWeekDto")



@_attrs_define
class CareWeekDto:
    

    week_start: datetime.date | Unset = UNSET
    due: int | Unset = UNSET
    """ Bạn được đổi hạn """
    on_time: int | Unset = UNSET
    late: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        week_start: str | Unset = UNSET
        if not isinstance(self.week_start, Unset):
            week_start = self.week_start.isoformat()

        due = self.due

        on_time = self.on_time

        late = self.late


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if week_start is not UNSET:
            field_dict["weekStart"] = week_start
        if due is not UNSET:
            field_dict["due"] = due
        if on_time is not UNSET:
            field_dict["onTime"] = on_time
        if late is not UNSET:
            field_dict["late"] = late

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _week_start = d.pop("weekStart", UNSET)
        week_start: datetime.date | Unset
        if isinstance(_week_start,  Unset):
            week_start = UNSET
        else:
            week_start = datetime.date.fromisoformat(_week_start)




        due = d.pop("due", UNSET)

        on_time = d.pop("onTime", UNSET)

        late = d.pop("late", UNSET)

        care_week_dto = cls(
            week_start=week_start,
            due=due,
            on_time=on_time,
            late=late,
        )

        return care_week_dto

