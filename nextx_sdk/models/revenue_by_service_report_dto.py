from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.revenue_by_service_full_item_dto import RevenueByServiceFullItemDto
  from ..models.revenue_by_service_time_dto import RevenueByServiceTimeDto





T = TypeVar("T", bound="RevenueByServiceReportDto")



@_attrs_define
class RevenueByServiceReportDto:
    

    by_service: list[RevenueByServiceFullItemDto] | None
    total_revenue: float
    """ Tổng doanh thu, VND """
    total_checkins: int
    unattributed_revenue: float
    unattributed_count: int
    unlinked_revenue: float
    unlinked_count: int
    timeline: list[RevenueByServiceTimeDto] | None | Unset = UNSET
    """ Dòng thời gian """





    def to_dict(self) -> dict[str, Any]:
        from ..models.revenue_by_service_full_item_dto import RevenueByServiceFullItemDto # noqa: PLC0415
        from ..models.revenue_by_service_time_dto import RevenueByServiceTimeDto # noqa: PLC0415
        by_service: list[dict[str, Any]] | None
        if isinstance(self.by_service, list):
            by_service = []
            for by_service_type_0_item_data in self.by_service:
                by_service_type_0_item = by_service_type_0_item_data.to_dict()
                by_service.append(by_service_type_0_item)


        else:
            by_service = self.by_service

        total_revenue = self.total_revenue

        total_checkins = self.total_checkins

        unattributed_revenue = self.unattributed_revenue

        unattributed_count = self.unattributed_count

        unlinked_revenue = self.unlinked_revenue

        unlinked_count = self.unlinked_count

        timeline: list[dict[str, Any]] | None | Unset
        if isinstance(self.timeline, Unset):
            timeline = UNSET
        elif isinstance(self.timeline, list):
            timeline = []
            for timeline_type_0_item_data in self.timeline:
                timeline_type_0_item = timeline_type_0_item_data.to_dict()
                timeline.append(timeline_type_0_item)


        else:
            timeline = self.timeline


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "byService": by_service,
            "totalRevenue": total_revenue,
            "totalCheckins": total_checkins,
            "unattributedRevenue": unattributed_revenue,
            "unattributedCount": unattributed_count,
            "unlinkedRevenue": unlinked_revenue,
            "unlinkedCount": unlinked_count,
        })
        if timeline is not UNSET:
            field_dict["timeline"] = timeline

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.revenue_by_service_full_item_dto import RevenueByServiceFullItemDto # noqa: PLC0415
        from ..models.revenue_by_service_time_dto import RevenueByServiceTimeDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_by_service(data: object) -> list[RevenueByServiceFullItemDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_service_type_0 = []
                _by_service_type_0 = data
                for by_service_type_0_item_data in (_by_service_type_0):
                    by_service_type_0_item = RevenueByServiceFullItemDto.from_dict(by_service_type_0_item_data)



                    by_service_type_0.append(by_service_type_0_item)

                return by_service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RevenueByServiceFullItemDto] | None, data)

        by_service = _parse_by_service(d.pop("byService"))


        total_revenue = d.pop("totalRevenue")

        total_checkins = d.pop("totalCheckins")

        unattributed_revenue = d.pop("unattributedRevenue")

        unattributed_count = d.pop("unattributedCount")

        unlinked_revenue = d.pop("unlinkedRevenue")

        unlinked_count = d.pop("unlinkedCount")

        def _parse_timeline(data: object) -> list[RevenueByServiceTimeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                timeline_type_0 = []
                _timeline_type_0 = data
                for timeline_type_0_item_data in (_timeline_type_0):
                    timeline_type_0_item = RevenueByServiceTimeDto.from_dict(timeline_type_0_item_data)



                    timeline_type_0.append(timeline_type_0_item)

                return timeline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RevenueByServiceTimeDto] | None | Unset, data)

        timeline = _parse_timeline(d.pop("timeline", UNSET))


        revenue_by_service_report_dto = cls(
            by_service=by_service,
            total_revenue=total_revenue,
            total_checkins=total_checkins,
            unattributed_revenue=unattributed_revenue,
            unattributed_count=unattributed_count,
            unlinked_revenue=unlinked_revenue,
            unlinked_count=unlinked_count,
            timeline=timeline,
        )

        return revenue_by_service_report_dto

