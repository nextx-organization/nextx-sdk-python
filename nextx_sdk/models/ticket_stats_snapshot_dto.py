from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TicketStatsSnapshotDto")



@_attrs_define
class TicketStatsSnapshotDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    open_: int | Unset = UNSET
    """ Số đang mở """
    in_progress: int | Unset = UNSET
    """ Số phiếu đang xử lý """
    resolved: int | Unset = UNSET
    """ Số phiếu đã xử lý """
    closed: int | Unset = UNSET
    """ Số phiếu đã đóng """
    resolution_rate_percent: float | Unset = UNSET
    """ Tỷ lệ phiếu đã xử lý, % """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        open_ = self.open_

        in_progress = self.in_progress

        resolved = self.resolved

        closed = self.closed

        resolution_rate_percent = self.resolution_rate_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if open_ is not UNSET:
            field_dict["open"] = open_
        if in_progress is not UNSET:
            field_dict["inProgress"] = in_progress
        if resolved is not UNSET:
            field_dict["resolved"] = resolved
        if closed is not UNSET:
            field_dict["closed"] = closed
        if resolution_rate_percent is not UNSET:
            field_dict["resolutionRatePercent"] = resolution_rate_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        open_ = d.pop("open", UNSET)

        in_progress = d.pop("inProgress", UNSET)

        resolved = d.pop("resolved", UNSET)

        closed = d.pop("closed", UNSET)

        resolution_rate_percent = d.pop("resolutionRatePercent", UNSET)

        ticket_stats_snapshot_dto = cls(
            total=total,
            open_=open_,
            in_progress=in_progress,
            resolved=resolved,
            closed=closed,
            resolution_rate_percent=resolution_rate_percent,
        )

        return ticket_stats_snapshot_dto

