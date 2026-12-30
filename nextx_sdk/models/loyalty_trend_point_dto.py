from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LoyaltyTrendPointDto")



@_attrs_define
class LoyaltyTrendPointDto:
    

    month: None | str
    """ Tháng, 1 đến 12 """
    points_earned: int
    """ Điểm đã tích """
    points_redeemed: int
    """ Điểm đã đổi """





    def to_dict(self) -> dict[str, Any]:
        month: None | str
        month = self.month

        points_earned = self.points_earned

        points_redeemed = self.points_redeemed


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "month": month,
            "pointsEarned": points_earned,
            "pointsRedeemed": points_redeemed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_month(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        month = _parse_month(d.pop("month"))


        points_earned = d.pop("pointsEarned")

        points_redeemed = d.pop("pointsRedeemed")

        loyalty_trend_point_dto = cls(
            month=month,
            points_earned=points_earned,
            points_redeemed=points_redeemed,
        )

        return loyalty_trend_point_dto

