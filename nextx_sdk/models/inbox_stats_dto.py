from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="InboxStatsDto")



@_attrs_define
class InboxStatsDto:
    

    pending_count: int | Unset = UNSET
    """ Số yêu cầu chờ duyệt """
    avg_processing_hours: float | Unset = UNSET
    """ Thời gian xử lý trung bình, giờ """
    approved_this_week: int | Unset = UNSET
    """ Số yêu cầu đã duyệt trong tuần """
    rejected_this_week: int | Unset = UNSET
    """ Số yêu cầu bị từ chối trong tuần """





    def to_dict(self) -> dict[str, Any]:
        pending_count = self.pending_count

        avg_processing_hours = self.avg_processing_hours

        approved_this_week = self.approved_this_week

        rejected_this_week = self.rejected_this_week


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if pending_count is not UNSET:
            field_dict["pendingCount"] = pending_count
        if avg_processing_hours is not UNSET:
            field_dict["avgProcessingHours"] = avg_processing_hours
        if approved_this_week is not UNSET:
            field_dict["approvedThisWeek"] = approved_this_week
        if rejected_this_week is not UNSET:
            field_dict["rejectedThisWeek"] = rejected_this_week

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pending_count = d.pop("pendingCount", UNSET)

        avg_processing_hours = d.pop("avgProcessingHours", UNSET)

        approved_this_week = d.pop("approvedThisWeek", UNSET)

        rejected_this_week = d.pop("rejectedThisWeek", UNSET)

        inbox_stats_dto = cls(
            pending_count=pending_count,
            avg_processing_hours=avg_processing_hours,
            approved_this_week=approved_this_week,
            rejected_this_week=rejected_this_week,
        )

        return inbox_stats_dto

