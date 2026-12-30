from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="TrainingWeekPointDto")



@_attrs_define
class TrainingWeekPointDto:
    

    week_start: datetime.date
    """ Ngày đầu tuần """
    sessions: int
    """ Số buổi tập trong tuần """
    volume_kg: float
    """ Khối lượng tập, kg """
    duration_min: int
    """ Thời gian tập, phút """





    def to_dict(self) -> dict[str, Any]:
        week_start = self.week_start.isoformat()

        sessions = self.sessions

        volume_kg = self.volume_kg

        duration_min = self.duration_min


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "weekStart": week_start,
            "sessions": sessions,
            "volumeKg": volume_kg,
            "durationMin": duration_min,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        week_start = datetime.date.fromisoformat(d.pop("weekStart"))




        sessions = d.pop("sessions")

        volume_kg = d.pop("volumeKg")

        duration_min = d.pop("durationMin")

        training_week_point_dto = cls(
            week_start=week_start,
            sessions=sessions,
            volume_kg=volume_kg,
            duration_min=duration_min,
        )

        return training_week_point_dto

