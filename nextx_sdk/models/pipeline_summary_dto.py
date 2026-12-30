from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PipelineSummaryDto")



@_attrs_define
class PipelineSummaryDto:
    

    live_value: float | Unset = UNSET
    """ Giá trị cơ hội có hoạt động trong 30 ngày qua, VND """
    live_count: int | Unset = UNSET
    """ Số cơ hội có hoạt động trong 30 ngày qua """
    stalled: int | Unset = UNSET
    """ Số cơ hội đã 15 đến 30 ngày không có hoạt động """
    dead: int | Unset = UNSET
    """ Số cơ hội hơn 30 ngày không có hoạt động """
    dead_value: float | Unset = UNSET
    """ Giá trị cơ hội hơn 30 ngày không có hoạt động, VND """
    median_cycle_days: float | None | Unset = UNSET
    """ Số ngày từ lúc tạo đến lúc thắng, trung vị """





    def to_dict(self) -> dict[str, Any]:
        live_value = self.live_value

        live_count = self.live_count

        stalled = self.stalled

        dead = self.dead

        dead_value = self.dead_value

        median_cycle_days: float | None | Unset
        if isinstance(self.median_cycle_days, Unset):
            median_cycle_days = UNSET
        else:
            median_cycle_days = self.median_cycle_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if live_value is not UNSET:
            field_dict["liveValue"] = live_value
        if live_count is not UNSET:
            field_dict["liveCount"] = live_count
        if stalled is not UNSET:
            field_dict["stalled"] = stalled
        if dead is not UNSET:
            field_dict["dead"] = dead
        if dead_value is not UNSET:
            field_dict["deadValue"] = dead_value
        if median_cycle_days is not UNSET:
            field_dict["medianCycleDays"] = median_cycle_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        live_value = d.pop("liveValue", UNSET)

        live_count = d.pop("liveCount", UNSET)

        stalled = d.pop("stalled", UNSET)

        dead = d.pop("dead", UNSET)

        dead_value = d.pop("deadValue", UNSET)

        def _parse_median_cycle_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_cycle_days = _parse_median_cycle_days(d.pop("medianCycleDays", UNSET))


        pipeline_summary_dto = cls(
            live_value=live_value,
            live_count=live_count,
            stalled=stalled,
            dead=dead,
            dead_value=dead_value,
            median_cycle_days=median_cycle_days,
        )

        return pipeline_summary_dto

