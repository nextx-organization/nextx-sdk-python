from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="GoalOutcomePeriodPointDto")



@_attrs_define
class GoalOutcomePeriodPointDto:
    

    period: None | str
    """ Kỳ """
    start: datetime.date
    """ Giờ bắt đầu """
    end: datetime.date
    """ Giờ kết thúc """
    good: int
    """ Số hội viên đạt tốt """
    average: int
    """ Số hội viên đạt trung bình """
    none: int
    """ Số hội viên chưa đạt """
    tracked: int
    """ Số hội viên có đặt mục tiêu """





    def to_dict(self) -> dict[str, Any]:
        period: None | str
        period = self.period

        start = self.start.isoformat()

        end = self.end.isoformat()

        good = self.good

        average = self.average

        none = self.none

        tracked = self.tracked


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "period": period,
            "start": start,
            "end": end,
            "good": good,
            "average": average,
            "none": none,
            "tracked": tracked,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_period(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        period = _parse_period(d.pop("period"))


        start = datetime.date.fromisoformat(d.pop("start"))




        end = datetime.date.fromisoformat(d.pop("end"))




        good = d.pop("good")

        average = d.pop("average")

        none = d.pop("none")

        tracked = d.pop("tracked")

        goal_outcome_period_point_dto = cls(
            period=period,
            start=start,
            end=end,
            good=good,
            average=average,
            none=none,
            tracked=tracked,
        )

        return goal_outcome_period_point_dto

