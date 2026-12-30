from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PurchaseOrderStatsDto")



@_attrs_define
class PurchaseOrderStatsDto:
    

    total_orders: int | Unset = UNSET
    """ Tổng số đơn """
    pending_orders: int | Unset = UNSET
    """ Số đơn mua đang chờ """
    closed_orders: int | Unset = UNSET
    """ Số đơn mua đã đóng """
    total_value: float | Unset = UNSET
    """ Tổng giá trị, VND """





    def to_dict(self) -> dict[str, Any]:
        total_orders = self.total_orders

        pending_orders = self.pending_orders

        closed_orders = self.closed_orders

        total_value = self.total_value


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_orders is not UNSET:
            field_dict["totalOrders"] = total_orders
        if pending_orders is not UNSET:
            field_dict["pendingOrders"] = pending_orders
        if closed_orders is not UNSET:
            field_dict["closedOrders"] = closed_orders
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_orders = d.pop("totalOrders", UNSET)

        pending_orders = d.pop("pendingOrders", UNSET)

        closed_orders = d.pop("closedOrders", UNSET)

        total_value = d.pop("totalValue", UNSET)

        purchase_order_stats_dto = cls(
            total_orders=total_orders,
            pending_orders=pending_orders,
            closed_orders=closed_orders,
            total_value=total_value,
        )

        return purchase_order_stats_dto

