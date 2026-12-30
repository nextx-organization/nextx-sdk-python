from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TopLoyaltyMemberDto")



@_attrs_define
class TopLoyaltyMemberDto:
    

    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    full_name: None | str
    """ Họ và tên """
    total_points: int
    """ Tổng điểm """
    points_this_month: int
    """ Điểm tích trong tháng """
    redemption_count: int
    """ Số lượt đổi điểm """





    def to_dict(self) -> dict[str, Any]:
        gym_profile_id = str(self.gym_profile_id)

        full_name: None | str
        full_name = self.full_name

        total_points = self.total_points

        points_this_month = self.points_this_month

        redemption_count = self.redemption_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "gymProfileId": gym_profile_id,
            "fullName": full_name,
            "totalPoints": total_points,
            "pointsThisMonth": points_this_month,
            "redemptionCount": redemption_count,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        total_points = d.pop("totalPoints")

        points_this_month = d.pop("pointsThisMonth")

        redemption_count = d.pop("redemptionCount")

        top_loyalty_member_dto = cls(
            gym_profile_id=gym_profile_id,
            full_name=full_name,
            total_points=total_points,
            points_this_month=points_this_month,
            redemption_count=redemption_count,
        )

        return top_loyalty_member_dto

