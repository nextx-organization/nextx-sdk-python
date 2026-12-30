from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ApplicableTimeslotDto")



@_attrs_define
class ApplicableTimeslotDto:
    

    timeslot_id: UUID
    """ Id khung giờ """
    label: None | str
    """ Nhãn hiển thị """
    start_time: str
    """ Giờ bắt đầu """
    end_time: str
    """ Giờ kết thúc """





    def to_dict(self) -> dict[str, Any]:
        timeslot_id = str(self.timeslot_id)

        label: None | str
        label = self.label

        start_time = self.start_time

        end_time = self.end_time


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "timeslotId": timeslot_id,
            "label": label,
            "startTime": start_time,
            "endTime": end_time,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timeslot_id = UUID(d.pop("timeslotId"))




        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        start_time = d.pop("startTime")

        end_time = d.pop("endTime")

        applicable_timeslot_dto = cls(
            timeslot_id=timeslot_id,
            label=label,
            start_time=start_time,
            end_time=end_time,
        )

        return applicable_timeslot_dto

