from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.orders_order_stats_snapshot_dto import OrdersOrderStatsSnapshotDto





T = TypeVar("T", bound="CrmOrdersOrderStatsDto")



@_attrs_define
class CrmOrdersOrderStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    draft: int | Unset = UNSET
    """ Số nháp """
    confirmed: int | Unset = UNSET
    """ Số đã xác nhận """
    shipping: int | Unset = UNSET
    """ Số đang giao """
    completed: int | Unset = UNSET
    """ Số đã hoàn tất """
    cancelled: int | Unset = UNSET
    """ Số đã huỷ """
    total_revenue: float | Unset = UNSET
    """ Tổng doanh thu, VND """
    completion_rate_percent: float | Unset = UNSET
    """ Tỷ lệ hoàn tất, % """
    previous_month: OrdersOrderStatsSnapshotDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.orders_order_stats_snapshot_dto import OrdersOrderStatsSnapshotDto # noqa: PLC0415
        total = self.total

        draft = self.draft

        confirmed = self.confirmed

        shipping = self.shipping

        completed = self.completed

        cancelled = self.cancelled

        total_revenue = self.total_revenue

        completion_rate_percent = self.completion_rate_percent

        previous_month: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous_month, Unset):
            previous_month = self.previous_month.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if draft is not UNSET:
            field_dict["draft"] = draft
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if shipping is not UNSET:
            field_dict["shipping"] = shipping
        if completed is not UNSET:
            field_dict["completed"] = completed
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled
        if total_revenue is not UNSET:
            field_dict["totalRevenue"] = total_revenue
        if completion_rate_percent is not UNSET:
            field_dict["completionRatePercent"] = completion_rate_percent
        if previous_month is not UNSET:
            field_dict["previousMonth"] = previous_month

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.orders_order_stats_snapshot_dto import OrdersOrderStatsSnapshotDto # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        draft = d.pop("draft", UNSET)

        confirmed = d.pop("confirmed", UNSET)

        shipping = d.pop("shipping", UNSET)

        completed = d.pop("completed", UNSET)

        cancelled = d.pop("cancelled", UNSET)

        total_revenue = d.pop("totalRevenue", UNSET)

        completion_rate_percent = d.pop("completionRatePercent", UNSET)

        _previous_month = d.pop("previousMonth", UNSET)
        previous_month: OrdersOrderStatsSnapshotDto | Unset
        if isinstance(_previous_month,  Unset):
            previous_month = UNSET
        else:
            previous_month = OrdersOrderStatsSnapshotDto.from_dict(_previous_month)




        crm_orders_order_stats_dto = cls(
            total=total,
            draft=draft,
            confirmed=confirmed,
            shipping=shipping,
            completed=completed,
            cancelled=cancelled,
            total_revenue=total_revenue,
            completion_rate_percent=completion_rate_percent,
            previous_month=previous_month,
        )

        return crm_orders_order_stats_dto

