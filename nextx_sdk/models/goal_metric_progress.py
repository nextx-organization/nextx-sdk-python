from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GoalMetricProgress")



@_attrs_define
class GoalMetricProgress:
    

    metric: None | str | Unset = UNSET
    """ Chỉ số """
    baseline: float | None | Unset = UNSET
    """ Mốc ban đầu """
    target: float | None | Unset = UNSET
    """ Mục tiêu """
    current: float | None | Unset = UNSET
    """ Kỳ này """
    progress_pct: float | None | Unset = UNSET
    """ Tiến độ, % """





    def to_dict(self) -> dict[str, Any]:
        metric: None | str | Unset
        if isinstance(self.metric, Unset):
            metric = UNSET
        else:
            metric = self.metric

        baseline: float | None | Unset
        if isinstance(self.baseline, Unset):
            baseline = UNSET
        else:
            baseline = self.baseline

        target: float | None | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        current: float | None | Unset
        if isinstance(self.current, Unset):
            current = UNSET
        else:
            current = self.current

        progress_pct: float | None | Unset
        if isinstance(self.progress_pct, Unset):
            progress_pct = UNSET
        else:
            progress_pct = self.progress_pct


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if metric is not UNSET:
            field_dict["metric"] = metric
        if baseline is not UNSET:
            field_dict["baseline"] = baseline
        if target is not UNSET:
            field_dict["target"] = target
        if current is not UNSET:
            field_dict["current"] = current
        if progress_pct is not UNSET:
            field_dict["progressPct"] = progress_pct

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_metric(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric = _parse_metric(d.pop("metric", UNSET))


        def _parse_baseline(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        baseline = _parse_baseline(d.pop("baseline", UNSET))


        def _parse_target(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target = _parse_target(d.pop("target", UNSET))


        def _parse_current(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current = _parse_current(d.pop("current", UNSET))


        def _parse_progress_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_pct = _parse_progress_pct(d.pop("progressPct", UNSET))


        goal_metric_progress = cls(
            metric=metric,
            baseline=baseline,
            target=target,
            current=current,
            progress_pct=progress_pct,
        )

        return goal_metric_progress

