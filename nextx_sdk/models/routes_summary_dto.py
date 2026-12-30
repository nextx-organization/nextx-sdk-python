from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RoutesSummaryDto")



@_attrs_define
class RoutesSummaryDto:
    

    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    active_count: int | Unset = UNSET
    """ Số tuyến đang chạy """
    suspended_count: int | Unset = UNSET
    """ Số tuyến tạm dừng """
    today_visit_count: int | Unset = UNSET
    """ Số lượt ghé hôm nay """
    today_completed_count: int | Unset = UNSET
    """ Số đã xong hôm nay """





    def to_dict(self) -> dict[str, Any]:
        total_count = self.total_count

        active_count = self.active_count

        suspended_count = self.suspended_count

        today_visit_count = self.today_visit_count

        today_completed_count = self.today_completed_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if active_count is not UNSET:
            field_dict["activeCount"] = active_count
        if suspended_count is not UNSET:
            field_dict["suspendedCount"] = suspended_count
        if today_visit_count is not UNSET:
            field_dict["todayVisitCount"] = today_visit_count
        if today_completed_count is not UNSET:
            field_dict["todayCompletedCount"] = today_completed_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_count = d.pop("totalCount", UNSET)

        active_count = d.pop("activeCount", UNSET)

        suspended_count = d.pop("suspendedCount", UNSET)

        today_visit_count = d.pop("todayVisitCount", UNSET)

        today_completed_count = d.pop("todayCompletedCount", UNSET)

        routes_summary_dto = cls(
            total_count=total_count,
            active_count=active_count,
            suspended_count=suspended_count,
            today_visit_count=today_visit_count,
            today_completed_count=today_completed_count,
        )

        return routes_summary_dto

