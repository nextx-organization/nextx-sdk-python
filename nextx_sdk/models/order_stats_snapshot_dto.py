from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderStatsSnapshotDto")



@_attrs_define
class OrderStatsSnapshotDto:
    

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
    total_revenue: int | Unset = UNSET
    """ Tổng doanh thu, VND """
    completion_rate_percent: float | Unset = UNSET
    """ Tỷ lệ hoàn tất, % """
    total_paid: int | Unset = UNSET
    """ Tổng đã trả, VND """
    total_debt: int | Unset = UNSET
    """ Tổng nợ, VND """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        draft = self.draft

        confirmed = self.confirmed

        shipping = self.shipping

        completed = self.completed

        cancelled = self.cancelled

        total_revenue = self.total_revenue

        completion_rate_percent = self.completion_rate_percent

        total_paid = self.total_paid

        total_debt = self.total_debt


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
        if total_paid is not UNSET:
            field_dict["totalPaid"] = total_paid
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        draft = d.pop("draft", UNSET)

        confirmed = d.pop("confirmed", UNSET)

        shipping = d.pop("shipping", UNSET)

        completed = d.pop("completed", UNSET)

        cancelled = d.pop("cancelled", UNSET)

        total_revenue = d.pop("totalRevenue", UNSET)

        completion_rate_percent = d.pop("completionRatePercent", UNSET)

        total_paid = d.pop("totalPaid", UNSET)

        total_debt = d.pop("totalDebt", UNSET)

        order_stats_snapshot_dto = cls(
            total=total,
            draft=draft,
            confirmed=confirmed,
            shipping=shipping,
            completed=completed,
            cancelled=cancelled,
            total_revenue=total_revenue,
            completion_rate_percent=completion_rate_percent,
            total_paid=total_paid,
            total_debt=total_debt,
        )

        return order_stats_snapshot_dto

