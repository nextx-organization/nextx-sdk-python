from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.chart_series_dto import ChartSeriesDto





T = TypeVar("T", bound="BodyMeasurementChartDto")



@_attrs_define
class BodyMeasurementChartDto:
    

    labels: list[str] | None
    """ Các nhãn """
    series: list[ChartSeriesDto] | None
    """ Ký hiệu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.chart_series_dto import ChartSeriesDto # noqa: PLC0415
        labels: list[str] | None
        if isinstance(self.labels, list):
            labels = self.labels


        else:
            labels = self.labels

        series: list[dict[str, Any]] | None
        if isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)


        else:
            series = self.series


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "labels": labels,
            "series": series,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chart_series_dto import ChartSeriesDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_labels(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                labels_type_0 = cast(list[str], data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        labels = _parse_labels(d.pop("labels"))


        def _parse_series(data: object) -> list[ChartSeriesDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in (_series_type_0):
                    series_type_0_item = ChartSeriesDto.from_dict(series_type_0_item_data)



                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChartSeriesDto] | None, data)

        series = _parse_series(d.pop("series"))


        body_measurement_chart_dto = cls(
            labels=labels,
            series=series,
        )

        return body_measurement_chart_dto

