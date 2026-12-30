from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CustomerStatsDto")



@_attrs_define
class CustomerStatsDto:
    

    total_customers: int | Unset = UNSET
    vip_count: int | Unset = UNSET
    active_customers: int | Unset = UNSET
    new_customers_30_days: int | Unset = UNSET
    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """
    revenue_this_month: float | Unset = UNSET
    total_revenue: float | Unset = UNSET
    """ Tổng doanh thu, VND """





    def to_dict(self) -> dict[str, Any]:
        total_customers = self.total_customers

        vip_count = self.vip_count

        active_customers = self.active_customers

        new_customers_30_days = self.new_customers_30_days

        total_debt = self.total_debt

        revenue_this_month = self.revenue_this_month

        total_revenue = self.total_revenue


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_customers is not UNSET:
            field_dict["totalCustomers"] = total_customers
        if vip_count is not UNSET:
            field_dict["vipCount"] = vip_count
        if active_customers is not UNSET:
            field_dict["activeCustomers"] = active_customers
        if new_customers_30_days is not UNSET:
            field_dict["newCustomers30Days"] = new_customers_30_days
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if revenue_this_month is not UNSET:
            field_dict["revenueThisMonth"] = revenue_this_month
        if total_revenue is not UNSET:
            field_dict["totalRevenue"] = total_revenue

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_customers = d.pop("totalCustomers", UNSET)

        vip_count = d.pop("vipCount", UNSET)

        active_customers = d.pop("activeCustomers", UNSET)

        new_customers_30_days = d.pop("newCustomers30Days", UNSET)

        total_debt = d.pop("totalDebt", UNSET)

        revenue_this_month = d.pop("revenueThisMonth", UNSET)

        total_revenue = d.pop("totalRevenue", UNSET)

        customer_stats_dto = cls(
            total_customers=total_customers,
            vip_count=vip_count,
            active_customers=active_customers,
            new_customers_30_days=new_customers_30_days,
            total_debt=total_debt,
            revenue_this_month=revenue_this_month,
            total_revenue=total_revenue,
        )

        return customer_stats_dto

