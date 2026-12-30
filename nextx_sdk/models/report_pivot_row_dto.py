from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReportPivotRowDto")



@_attrs_define
class ReportPivotRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    opportunity_count: int | Unset = UNSET
    """ Số cơ hội bán hàng """
    won_count: int | Unset = UNSET
    """ Số cơ hội thắng """
    revenue: float | Unset = UNSET
    """ Doanh thu, VND """
    forecast: float | Unset = UNSET
    """ Dự báo """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        opportunity_count = self.opportunity_count

        won_count = self.won_count

        revenue = self.revenue

        forecast = self.forecast


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if opportunity_count is not UNSET:
            field_dict["opportunityCount"] = opportunity_count
        if won_count is not UNSET:
            field_dict["wonCount"] = won_count
        if revenue is not UNSET:
            field_dict["revenue"] = revenue
        if forecast is not UNSET:
            field_dict["forecast"] = forecast

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        opportunity_count = d.pop("opportunityCount", UNSET)

        won_count = d.pop("wonCount", UNSET)

        revenue = d.pop("revenue", UNSET)

        forecast = d.pop("forecast", UNSET)

        report_pivot_row_dto = cls(
            key=key,
            label=label,
            opportunity_count=opportunity_count,
            won_count=won_count,
            revenue=revenue,
            forecast=forecast,
        )

        return report_pivot_row_dto

