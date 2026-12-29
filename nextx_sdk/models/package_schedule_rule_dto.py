from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PackageScheduleRuleDto")



@_attrs_define
class PackageScheduleRuleDto:
    

    days_of_week: list[str] | None
    """ Các thứ trong tuần """
    timeslot_ids: list[UUID] | None
    """ Id các khung giờ """





    def to_dict(self) -> dict[str, Any]:
        days_of_week: list[str] | None
        if isinstance(self.days_of_week, list):
            days_of_week = self.days_of_week


        else:
            days_of_week = self.days_of_week

        timeslot_ids: list[str] | None
        if isinstance(self.timeslot_ids, list):
            timeslot_ids = []
            for timeslot_ids_type_0_item_data in self.timeslot_ids:
                timeslot_ids_type_0_item = str(timeslot_ids_type_0_item_data)
                timeslot_ids.append(timeslot_ids_type_0_item)


        else:
            timeslot_ids = self.timeslot_ids


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "daysOfWeek": days_of_week,
            "timeslotIds": timeslot_ids,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_days_of_week(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_of_week_type_0 = cast(list[str], data)

                return days_of_week_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        days_of_week = _parse_days_of_week(d.pop("daysOfWeek"))


        def _parse_timeslot_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                timeslot_ids_type_0 = []
                _timeslot_ids_type_0 = data
                for timeslot_ids_type_0_item_data in (_timeslot_ids_type_0):
                    timeslot_ids_type_0_item = UUID(timeslot_ids_type_0_item_data)



                    timeslot_ids_type_0.append(timeslot_ids_type_0_item)

                return timeslot_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        timeslot_ids = _parse_timeslot_ids(d.pop("timeslotIds"))


        package_schedule_rule_dto = cls(
            days_of_week=days_of_week,
            timeslot_ids=timeslot_ids,
        )

        return package_schedule_rule_dto

