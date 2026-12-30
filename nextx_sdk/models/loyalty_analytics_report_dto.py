from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.loyalty_overview_dto import LoyaltyOverviewDto
  from ..models.loyalty_trend_point_dto import LoyaltyTrendPointDto
  from ..models.top_loyalty_member_dto import TopLoyaltyMemberDto





T = TypeVar("T", bound="LoyaltyAnalyticsReportDto")



@_attrs_define
class LoyaltyAnalyticsReportDto:
    

    overview: LoyaltyOverviewDto
    monthly_trend: list[LoyaltyTrendPointDto] | None
    """ Số liệu theo tháng """
    top_members: list[TopLoyaltyMemberDto] | None
    """ Hội viên nhiều điểm nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.loyalty_overview_dto import LoyaltyOverviewDto # noqa: PLC0415
        from ..models.loyalty_trend_point_dto import LoyaltyTrendPointDto # noqa: PLC0415
        from ..models.top_loyalty_member_dto import TopLoyaltyMemberDto # noqa: PLC0415
        overview = self.overview.to_dict()

        monthly_trend: list[dict[str, Any]] | None
        if isinstance(self.monthly_trend, list):
            monthly_trend = []
            for monthly_trend_type_0_item_data in self.monthly_trend:
                monthly_trend_type_0_item = monthly_trend_type_0_item_data.to_dict()
                monthly_trend.append(monthly_trend_type_0_item)


        else:
            monthly_trend = self.monthly_trend

        top_members: list[dict[str, Any]] | None
        if isinstance(self.top_members, list):
            top_members = []
            for top_members_type_0_item_data in self.top_members:
                top_members_type_0_item = top_members_type_0_item_data.to_dict()
                top_members.append(top_members_type_0_item)


        else:
            top_members = self.top_members


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "overview": overview,
            "monthlyTrend": monthly_trend,
            "topMembers": top_members,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.loyalty_overview_dto import LoyaltyOverviewDto # noqa: PLC0415
        from ..models.loyalty_trend_point_dto import LoyaltyTrendPointDto # noqa: PLC0415
        from ..models.top_loyalty_member_dto import TopLoyaltyMemberDto # noqa: PLC0415
        d = dict(src_dict)
        overview = LoyaltyOverviewDto.from_dict(d.pop("overview"))




        def _parse_monthly_trend(data: object) -> list[LoyaltyTrendPointDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                monthly_trend_type_0 = []
                _monthly_trend_type_0 = data
                for monthly_trend_type_0_item_data in (_monthly_trend_type_0):
                    monthly_trend_type_0_item = LoyaltyTrendPointDto.from_dict(monthly_trend_type_0_item_data)



                    monthly_trend_type_0.append(monthly_trend_type_0_item)

                return monthly_trend_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LoyaltyTrendPointDto] | None, data)

        monthly_trend = _parse_monthly_trend(d.pop("monthlyTrend"))


        def _parse_top_members(data: object) -> list[TopLoyaltyMemberDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                top_members_type_0 = []
                _top_members_type_0 = data
                for top_members_type_0_item_data in (_top_members_type_0):
                    top_members_type_0_item = TopLoyaltyMemberDto.from_dict(top_members_type_0_item_data)



                    top_members_type_0.append(top_members_type_0_item)

                return top_members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TopLoyaltyMemberDto] | None, data)

        top_members = _parse_top_members(d.pop("topMembers"))


        loyalty_analytics_report_dto = cls(
            overview=overview,
            monthly_trend=monthly_trend,
            top_members=top_members,
        )

        return loyalty_analytics_report_dto

