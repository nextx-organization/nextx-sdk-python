from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ProgramEnrollmentStatsDto")



@_attrs_define
class ProgramEnrollmentStatsDto:
    

    running: int
    """ Số lượt đang tập """
    awaiting_start: int
    """ Số lượt chờ bắt đầu """
    with_open_alerts: int
    """ Số lượt có cảnh báo chưa xử lý """
    approaching_milestone: int
    """ Số lượt có mốc đến hạn trong 7 ngày tới """
    overdue_evaluation: int
    """ Số lượt quá hạn đánh giá """
    completed: int
    """ Số đã hoàn tất """
    pass_rate_pct: float | None | Unset = UNSET
    """ Tỷ lệ đạt, % """





    def to_dict(self) -> dict[str, Any]:
        running = self.running

        awaiting_start = self.awaiting_start

        with_open_alerts = self.with_open_alerts

        approaching_milestone = self.approaching_milestone

        overdue_evaluation = self.overdue_evaluation

        completed = self.completed

        pass_rate_pct: float | None | Unset
        if isinstance(self.pass_rate_pct, Unset):
            pass_rate_pct = UNSET
        else:
            pass_rate_pct = self.pass_rate_pct


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "running": running,
            "awaitingStart": awaiting_start,
            "withOpenAlerts": with_open_alerts,
            "approachingMilestone": approaching_milestone,
            "overdueEvaluation": overdue_evaluation,
            "completed": completed,
        })
        if pass_rate_pct is not UNSET:
            field_dict["passRatePct"] = pass_rate_pct

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        running = d.pop("running")

        awaiting_start = d.pop("awaitingStart")

        with_open_alerts = d.pop("withOpenAlerts")

        approaching_milestone = d.pop("approachingMilestone")

        overdue_evaluation = d.pop("overdueEvaluation")

        completed = d.pop("completed")

        def _parse_pass_rate_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pass_rate_pct = _parse_pass_rate_pct(d.pop("passRatePct", UNSET))


        program_enrollment_stats_dto = cls(
            running=running,
            awaiting_start=awaiting_start,
            with_open_alerts=with_open_alerts,
            approaching_milestone=approaching_milestone,
            overdue_evaluation=overdue_evaluation,
            completed=completed,
            pass_rate_pct=pass_rate_pct,
        )

        return program_enrollment_stats_dto

