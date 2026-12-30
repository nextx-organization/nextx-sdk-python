from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="StockMovementsSummaryDto")



@_attrs_define
class StockMovementsSummaryDto:
    

    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    inflow: float | Unset = UNSET
    """ Tổng số lượng nhập """
    outflow: float | Unset = UNSET
    """ Tổng số lượng xuất """
    net: float | Unset = UNSET
    """ Chênh lệch số lượng """





    def to_dict(self) -> dict[str, Any]:
        total_count = self.total_count

        inflow = self.inflow

        outflow = self.outflow

        net = self.net


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if inflow is not UNSET:
            field_dict["inflow"] = inflow
        if outflow is not UNSET:
            field_dict["outflow"] = outflow
        if net is not UNSET:
            field_dict["net"] = net

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_count = d.pop("totalCount", UNSET)

        inflow = d.pop("inflow", UNSET)

        outflow = d.pop("outflow", UNSET)

        net = d.pop("net", UNSET)

        stock_movements_summary_dto = cls(
            total_count=total_count,
            inflow=inflow,
            outflow=outflow,
            net=net,
        )

        return stock_movements_summary_dto

