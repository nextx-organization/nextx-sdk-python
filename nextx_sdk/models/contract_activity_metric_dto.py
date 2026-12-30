from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ContractActivityMetricDto")



@_attrs_define
class ContractActivityMetricDto:
    

    count: int
    """ Số lượng """
    revenue: float
    """ Doanh thu, VND """





    def to_dict(self) -> dict[str, Any]:
        count = self.count

        revenue = self.revenue


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "count": count,
            "revenue": revenue,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        revenue = d.pop("revenue")

        contract_activity_metric_dto = cls(
            count=count,
            revenue=revenue,
        )

        return contract_activity_metric_dto

