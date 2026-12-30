from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ServiceFrequencyTrendDto")



@_attrs_define
class ServiceFrequencyTrendDto:
    

    period: datetime.date
    """ Kỳ """
    checkin_count: int
    """ Số lượt vào """
    revenue: float
    """ Doanh thu, VND """





    def to_dict(self) -> dict[str, Any]:
        period = self.period.isoformat()

        checkin_count = self.checkin_count

        revenue = self.revenue


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "period": period,
            "checkinCount": checkin_count,
            "revenue": revenue,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = datetime.date.fromisoformat(d.pop("period"))




        checkin_count = d.pop("checkinCount")

        revenue = d.pop("revenue")

        service_frequency_trend_dto = cls(
            period=period,
            checkin_count=checkin_count,
            revenue=revenue,
        )

        return service_frequency_trend_dto

