from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ActiveNowKpiDto")



@_attrs_define
class ActiveNowKpiDto:
    

    current: int
    """ Kỳ này """
    avg_daily_mtd: float
    """ Trung bình mỗi ngày từ đầu tháng """
    peak_mtd: int
    """ Cao nhất từ đầu tháng """





    def to_dict(self) -> dict[str, Any]:
        current = self.current

        avg_daily_mtd = self.avg_daily_mtd

        peak_mtd = self.peak_mtd


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "current": current,
            "avgDailyMtd": avg_daily_mtd,
            "peakMtd": peak_mtd,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current = d.pop("current")

        avg_daily_mtd = d.pop("avgDailyMtd")

        peak_mtd = d.pop("peakMtd")

        active_now_kpi_dto = cls(
            current=current,
            avg_daily_mtd=avg_daily_mtd,
            peak_mtd=peak_mtd,
        )

        return active_now_kpi_dto

