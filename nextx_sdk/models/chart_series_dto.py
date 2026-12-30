from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ChartSeriesDto")



@_attrs_define
class ChartSeriesDto:
    

    metric: None | str
    """ Chỉ số """
    data: list[float] | None
    """ Dữ liệu """





    def to_dict(self) -> dict[str, Any]:
        metric: None | str
        metric = self.metric

        data: list[float] | None
        if isinstance(self.data, list):
            data = self.data


        else:
            data = self.data


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "metric": metric,
            "data": data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_metric(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        metric = _parse_metric(d.pop("metric"))


        def _parse_data(data: object) -> list[float] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_type_0 = cast(list[float], data)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None, data)

        data = _parse_data(d.pop("data"))


        chart_series_dto = cls(
            metric=metric,
            data=data,
        )

        return chart_series_dto

