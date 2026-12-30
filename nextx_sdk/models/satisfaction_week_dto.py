from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="SatisfactionWeekDto")



@_attrs_define
class SatisfactionWeekDto:
    

    week_start: datetime.date | Unset = UNSET
    """ Ngày đầu tuần """
    avg_score: float | Unset = UNSET
    """ Điểm trung bình """
    responses: int | Unset = UNSET
    """ Số câu trả lời """





    def to_dict(self) -> dict[str, Any]:
        week_start: str | Unset = UNSET
        if not isinstance(self.week_start, Unset):
            week_start = self.week_start.isoformat()

        avg_score = self.avg_score

        responses = self.responses


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if week_start is not UNSET:
            field_dict["weekStart"] = week_start
        if avg_score is not UNSET:
            field_dict["avgScore"] = avg_score
        if responses is not UNSET:
            field_dict["responses"] = responses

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




        avg_score = d.pop("avgScore", UNSET)

        responses = d.pop("responses", UNSET)

        satisfaction_week_dto = cls(
            week_start=week_start,
            avg_score=avg_score,
            responses=responses,
        )

        return satisfaction_week_dto

