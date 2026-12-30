from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CrmReportKpiDto")



@_attrs_define
class CrmReportKpiDto:
    

    forecast: float | Unset = UNSET
    """ Dự báo """
    open_count: int | Unset = UNSET
    """ Số đang mở """
    won_count: int | Unset = UNSET
    """ Số cơ hội thắng """
    lost_count: int | Unset = UNSET
    """ Số cơ hội thua """
    won_revenue: float | Unset = UNSET
    """ Giá trị cơ hội thắng, VND """
    avg_days_per_stage: float | None | Unset = UNSET
    """ Số ngày trung bình ở mỗi giai đoạn """





    def to_dict(self) -> dict[str, Any]:
        forecast = self.forecast

        open_count = self.open_count

        won_count = self.won_count

        lost_count = self.lost_count

        won_revenue = self.won_revenue

        avg_days_per_stage: float | None | Unset
        if isinstance(self.avg_days_per_stage, Unset):
            avg_days_per_stage = UNSET
        else:
            avg_days_per_stage = self.avg_days_per_stage


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if forecast is not UNSET:
            field_dict["forecast"] = forecast
        if open_count is not UNSET:
            field_dict["openCount"] = open_count
        if won_count is not UNSET:
            field_dict["wonCount"] = won_count
        if lost_count is not UNSET:
            field_dict["lostCount"] = lost_count
        if won_revenue is not UNSET:
            field_dict["wonRevenue"] = won_revenue
        if avg_days_per_stage is not UNSET:
            field_dict["avgDaysPerStage"] = avg_days_per_stage

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        forecast = d.pop("forecast", UNSET)

        open_count = d.pop("openCount", UNSET)

        won_count = d.pop("wonCount", UNSET)

        lost_count = d.pop("lostCount", UNSET)

        won_revenue = d.pop("wonRevenue", UNSET)

        def _parse_avg_days_per_stage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_days_per_stage = _parse_avg_days_per_stage(d.pop("avgDaysPerStage", UNSET))


        crm_report_kpi_dto = cls(
            forecast=forecast,
            open_count=open_count,
            won_count=won_count,
            lost_count=lost_count,
            won_revenue=won_revenue,
            avg_days_per_stage=avg_days_per_stage,
        )

        return crm_report_kpi_dto

