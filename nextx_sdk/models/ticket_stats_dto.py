from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.ticket_stats_snapshot_dto import TicketStatsSnapshotDto





T = TypeVar("T", bound="TicketStatsDto")



@_attrs_define
class TicketStatsDto:
    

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
    urgent: int | Unset = UNSET
    """ Số phiếu khẩn """
    resolution_rate_percent: float | Unset = UNSET
    """ Tỷ lệ phiếu đã xử lý, % """
    previous_month: TicketStatsSnapshotDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_stats_snapshot_dto import TicketStatsSnapshotDto # noqa: PLC0415
        total = self.total

        open_ = self.open_

        in_progress = self.in_progress

        resolved = self.resolved

        closed = self.closed

        urgent = self.urgent

        resolution_rate_percent = self.resolution_rate_percent

        previous_month: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous_month, Unset):
            previous_month = self.previous_month.to_dict()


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
        if urgent is not UNSET:
            field_dict["urgent"] = urgent
        if resolution_rate_percent is not UNSET:
            field_dict["resolutionRatePercent"] = resolution_rate_percent
        if previous_month is not UNSET:
            field_dict["previousMonth"] = previous_month

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_stats_snapshot_dto import TicketStatsSnapshotDto # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        open_ = d.pop("open", UNSET)

        in_progress = d.pop("inProgress", UNSET)

        resolved = d.pop("resolved", UNSET)

        closed = d.pop("closed", UNSET)

        urgent = d.pop("urgent", UNSET)

        resolution_rate_percent = d.pop("resolutionRatePercent", UNSET)

        _previous_month = d.pop("previousMonth", UNSET)
        previous_month: TicketStatsSnapshotDto | Unset
        if isinstance(_previous_month,  Unset):
            previous_month = UNSET
        else:
            previous_month = TicketStatsSnapshotDto.from_dict(_previous_month)




        ticket_stats_dto = cls(
            total=total,
            open_=open_,
            in_progress=in_progress,
            resolved=resolved,
            closed=closed,
            urgent=urgent,
            resolution_rate_percent=resolution_rate_percent,
            previous_month=previous_month,
        )

        return ticket_stats_dto

