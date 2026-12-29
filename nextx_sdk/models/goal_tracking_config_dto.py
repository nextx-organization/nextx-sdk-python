from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GoalTrackingConfigDto")



@_attrs_define
class GoalTrackingConfigDto:
    

    good_threshold_pct: int
    average_threshold_pct: int
    behind_tolerance_pct: int
    critical_lag_pct: int
    stale_measurement_days: int





    def to_dict(self) -> dict[str, Any]:
        good_threshold_pct = self.good_threshold_pct

        average_threshold_pct = self.average_threshold_pct

        behind_tolerance_pct = self.behind_tolerance_pct

        critical_lag_pct = self.critical_lag_pct

        stale_measurement_days = self.stale_measurement_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "goodThresholdPct": good_threshold_pct,
            "averageThresholdPct": average_threshold_pct,
            "behindTolerancePct": behind_tolerance_pct,
            "criticalLagPct": critical_lag_pct,
            "staleMeasurementDays": stale_measurement_days,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        good_threshold_pct = d.pop("goodThresholdPct")

        average_threshold_pct = d.pop("averageThresholdPct")

        behind_tolerance_pct = d.pop("behindTolerancePct")

        critical_lag_pct = d.pop("criticalLagPct")

        stale_measurement_days = d.pop("staleMeasurementDays")

        goal_tracking_config_dto = cls(
            good_threshold_pct=good_threshold_pct,
            average_threshold_pct=average_threshold_pct,
            behind_tolerance_pct=behind_tolerance_pct,
            critical_lag_pct=critical_lag_pct,
            stale_measurement_days=stale_measurement_days,
        )

        return goal_tracking_config_dto

