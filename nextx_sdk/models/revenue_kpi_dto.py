from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="RevenueKpiDto")



@_attrs_define
class RevenueKpiDto:
    

    today: float
    """ Hôm nay """
    mtd: float
    """ Từ đầu tháng """
    growth_percent: float
    """ Tăng trưởng, % """





    def to_dict(self) -> dict[str, Any]:
        today = self.today

        mtd = self.mtd

        growth_percent = self.growth_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "today": today,
            "mtd": mtd,
            "growthPercent": growth_percent,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        today = d.pop("today")

        mtd = d.pop("mtd")

        growth_percent = d.pop("growthPercent")

        revenue_kpi_dto = cls(
            today=today,
            mtd=mtd,
            growth_percent=growth_percent,
        )

        return revenue_kpi_dto

