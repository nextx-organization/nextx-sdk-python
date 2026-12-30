from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="LoyaltyOverviewDto")



@_attrs_define
class LoyaltyOverviewDto:
    

    active_loyalty_members: int
    """ Số hội viên đang tích điểm """
    total_points_earned: int
    """ Tổng điểm đã tích """
    redemptions_this_month: int
    """ Số lượt đổi điểm trong tháng """
    redemption_rate: float
    """ Tỷ lệ điểm đã đổi """





    def to_dict(self) -> dict[str, Any]:
        active_loyalty_members = self.active_loyalty_members

        total_points_earned = self.total_points_earned

        redemptions_this_month = self.redemptions_this_month

        redemption_rate = self.redemption_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "activeLoyaltyMembers": active_loyalty_members,
            "totalPointsEarned": total_points_earned,
            "redemptionsThisMonth": redemptions_this_month,
            "redemptionRate": redemption_rate,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active_loyalty_members = d.pop("activeLoyaltyMembers")

        total_points_earned = d.pop("totalPointsEarned")

        redemptions_this_month = d.pop("redemptionsThisMonth")

        redemption_rate = d.pop("redemptionRate")

        loyalty_overview_dto = cls(
            active_loyalty_members=active_loyalty_members,
            total_points_earned=total_points_earned,
            redemptions_this_month=redemptions_this_month,
            redemption_rate=redemption_rate,
        )

        return loyalty_overview_dto

