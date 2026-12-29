from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.goal_progress_dto_bucket import check_goal_progress_dto_bucket
from ..models.goal_progress_dto_bucket import GoalProgressDtoBucket
from ..models.goal_progress_dto_status import check_goal_progress_dto_status
from ..models.goal_progress_dto_status import GoalProgressDtoStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.goal_metric_progress import GoalMetricProgress





T = TypeVar("T", bound="GoalProgressDto")



@_attrs_define
class GoalProgressDto:
    

    time_pct: float
    """ Thời gian đã trôi qua, % """
    status: GoalProgressDtoStatus
    """ Trạng thái """
    color: None | str
    """ Màu hiển thị """
    bucket: GoalProgressDtoBucket
    """ Mức đạt: `GOOD` tốt, `AVERAGE` trung bình, `NONE` chưa có """
    metrics: list[GoalMetricProgress] | None
    """ Các chỉ số """
    days_since_measurement: int
    """ Số ngày từ lần đo gần nhất """
    result_pct: float | None | Unset = UNSET
    """ Kết quả đạt được, % """
    last_measured_at: datetime.datetime | None | Unset = UNSET
    """ Đo gần nhất lúc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.goal_metric_progress import GoalMetricProgress # noqa: PLC0415
        time_pct = self.time_pct

        status: str = self.status

        color: None | str
        color = self.color

        bucket: str = self.bucket

        metrics: list[dict[str, Any]] | None
        if isinstance(self.metrics, list):
            metrics = []
            for metrics_type_0_item_data in self.metrics:
                metrics_type_0_item = metrics_type_0_item_data.to_dict()
                metrics.append(metrics_type_0_item)


        else:
            metrics = self.metrics

        days_since_measurement = self.days_since_measurement

        result_pct: float | None | Unset
        if isinstance(self.result_pct, Unset):
            result_pct = UNSET
        else:
            result_pct = self.result_pct

        last_measured_at: None | str | Unset
        if isinstance(self.last_measured_at, Unset):
            last_measured_at = UNSET
        elif isinstance(self.last_measured_at, datetime.datetime):
            last_measured_at = self.last_measured_at.isoformat()
        else:
            last_measured_at = self.last_measured_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "timePct": time_pct,
            "status": status,
            "color": color,
            "bucket": bucket,
            "metrics": metrics,
            "daysSinceMeasurement": days_since_measurement,
        })
        if result_pct is not UNSET:
            field_dict["resultPct"] = result_pct
        if last_measured_at is not UNSET:
            field_dict["lastMeasuredAt"] = last_measured_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_metric_progress import GoalMetricProgress # noqa: PLC0415
        d = dict(src_dict)
        time_pct = d.pop("timePct")

        status = check_goal_progress_dto_status(d.pop("status"))




        def _parse_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        color = _parse_color(d.pop("color"))


        bucket = check_goal_progress_dto_bucket(d.pop("bucket"))




        def _parse_metrics(data: object) -> list[GoalMetricProgress] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                metrics_type_0 = []
                _metrics_type_0 = data
                for metrics_type_0_item_data in (_metrics_type_0):
                    metrics_type_0_item = GoalMetricProgress.from_dict(metrics_type_0_item_data)



                    metrics_type_0.append(metrics_type_0_item)

                return metrics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GoalMetricProgress] | None, data)

        metrics = _parse_metrics(d.pop("metrics"))


        days_since_measurement = d.pop("daysSinceMeasurement")

        def _parse_result_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        result_pct = _parse_result_pct(d.pop("resultPct", UNSET))


        def _parse_last_measured_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_measured_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_measured_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_measured_at = _parse_last_measured_at(d.pop("lastMeasuredAt", UNSET))


        goal_progress_dto = cls(
            time_pct=time_pct,
            status=status,
            color=color,
            bucket=bucket,
            metrics=metrics,
            days_since_measurement=days_since_measurement,
            result_pct=result_pct,
            last_measured_at=last_measured_at,
        )

        return goal_progress_dto

