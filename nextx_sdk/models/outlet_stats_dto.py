from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="OutletStatsDto")



@_attrs_define
class OutletStatsDto:
    

    total_visits: int | Unset = UNSET
    """ Tổng lượt ghé """
    last_visit_at: datetime.datetime | None | Unset = UNSET
    """ Ghé gần nhất lúc """
    total_orders: int | Unset = UNSET
    """ Tổng số đơn """
    total_revenue: float | None | Unset = UNSET
    """ Tổng doanh thu, VND """
    last_order_at: datetime.datetime | None | Unset = UNSET
    """ Đơn gần nhất lúc """
    owner_order_count: int | Unset = UNSET
    """ Số đơn của cả chủ điểm bán """
    owner_revenue: float | None | Unset = UNSET
    """ Doanh thu của cả chủ điểm bán, VND """
    unlinked_order_count: int | Unset = UNSET
    """ Số đơn chưa gắn điểm bán """
    is_partial: bool | Unset = UNSET
    """ Số liệu chưa đủ """
    avg_reorder_days: float | None | Unset = UNSET
    """ Số ngày trung bình giữa hai đơn """





    def to_dict(self) -> dict[str, Any]:
        total_visits = self.total_visits

        last_visit_at: None | str | Unset
        if isinstance(self.last_visit_at, Unset):
            last_visit_at = UNSET
        elif isinstance(self.last_visit_at, datetime.datetime):
            last_visit_at = self.last_visit_at.isoformat()
        else:
            last_visit_at = self.last_visit_at

        total_orders = self.total_orders

        total_revenue: float | None | Unset
        if isinstance(self.total_revenue, Unset):
            total_revenue = UNSET
        else:
            total_revenue = self.total_revenue

        last_order_at: None | str | Unset
        if isinstance(self.last_order_at, Unset):
            last_order_at = UNSET
        elif isinstance(self.last_order_at, datetime.datetime):
            last_order_at = self.last_order_at.isoformat()
        else:
            last_order_at = self.last_order_at

        owner_order_count = self.owner_order_count

        owner_revenue: float | None | Unset
        if isinstance(self.owner_revenue, Unset):
            owner_revenue = UNSET
        else:
            owner_revenue = self.owner_revenue

        unlinked_order_count = self.unlinked_order_count

        is_partial = self.is_partial

        avg_reorder_days: float | None | Unset
        if isinstance(self.avg_reorder_days, Unset):
            avg_reorder_days = UNSET
        else:
            avg_reorder_days = self.avg_reorder_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_visits is not UNSET:
            field_dict["totalVisits"] = total_visits
        if last_visit_at is not UNSET:
            field_dict["lastVisitAt"] = last_visit_at
        if total_orders is not UNSET:
            field_dict["totalOrders"] = total_orders
        if total_revenue is not UNSET:
            field_dict["totalRevenue"] = total_revenue
        if last_order_at is not UNSET:
            field_dict["lastOrderAt"] = last_order_at
        if owner_order_count is not UNSET:
            field_dict["ownerOrderCount"] = owner_order_count
        if owner_revenue is not UNSET:
            field_dict["ownerRevenue"] = owner_revenue
        if unlinked_order_count is not UNSET:
            field_dict["unlinkedOrderCount"] = unlinked_order_count
        if is_partial is not UNSET:
            field_dict["isPartial"] = is_partial
        if avg_reorder_days is not UNSET:
            field_dict["avgReorderDays"] = avg_reorder_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_visits = d.pop("totalVisits", UNSET)

        def _parse_last_visit_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_visit_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_visit_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_visit_at = _parse_last_visit_at(d.pop("lastVisitAt", UNSET))


        total_orders = d.pop("totalOrders", UNSET)

        def _parse_total_revenue(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_revenue = _parse_total_revenue(d.pop("totalRevenue", UNSET))


        def _parse_last_order_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_order_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_order_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_order_at = _parse_last_order_at(d.pop("lastOrderAt", UNSET))


        owner_order_count = d.pop("ownerOrderCount", UNSET)

        def _parse_owner_revenue(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        owner_revenue = _parse_owner_revenue(d.pop("ownerRevenue", UNSET))


        unlinked_order_count = d.pop("unlinkedOrderCount", UNSET)

        is_partial = d.pop("isPartial", UNSET)

        def _parse_avg_reorder_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_reorder_days = _parse_avg_reorder_days(d.pop("avgReorderDays", UNSET))


        outlet_stats_dto = cls(
            total_visits=total_visits,
            last_visit_at=last_visit_at,
            total_orders=total_orders,
            total_revenue=total_revenue,
            last_order_at=last_order_at,
            owner_order_count=owner_order_count,
            owner_revenue=owner_revenue,
            unlinked_order_count=unlinked_order_count,
            is_partial=is_partial,
            avg_reorder_days=avg_reorder_days,
        )

        return outlet_stats_dto

