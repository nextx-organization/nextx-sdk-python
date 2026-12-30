from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="CheckInKpiDto")



@_attrs_define
class CheckInKpiDto:
    

    today: int
    """ Hôm nay """
    mtd: int
    """ Từ đầu tháng """
    avg_daily_mtd: float
    """ Trung bình mỗi ngày từ đầu tháng """





    def to_dict(self) -> dict[str, Any]:
        today = self.today

        mtd = self.mtd

        avg_daily_mtd = self.avg_daily_mtd


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "today": today,
            "mtd": mtd,
            "avgDailyMtd": avg_daily_mtd,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        today = d.pop("today")

        mtd = d.pop("mtd")

        avg_daily_mtd = d.pop("avgDailyMtd")

        check_in_kpi_dto = cls(
            today=today,
            mtd=mtd,
            avg_daily_mtd=avg_daily_mtd,
        )

        return check_in_kpi_dto

