from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="IntegrationLoyaltyDto")



@_attrs_define
class IntegrationLoyaltyDto:
    

    member_id: UUID
    """ Id hội viên """
    current_points: int
    """ Điểm hiện có """
    lifetime_points: int
    """ Tổng điểm đã tích """
    points_expiry_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn điểm """





    def to_dict(self) -> dict[str, Any]:
        member_id = str(self.member_id)

        current_points = self.current_points

        lifetime_points = self.lifetime_points

        points_expiry_date: None | str | Unset
        if isinstance(self.points_expiry_date, Unset):
            points_expiry_date = UNSET
        elif isinstance(self.points_expiry_date, datetime.date):
            points_expiry_date = self.points_expiry_date.isoformat()
        else:
            points_expiry_date = self.points_expiry_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "memberId": member_id,
            "currentPoints": current_points,
            "lifetimePoints": lifetime_points,
        })
        if points_expiry_date is not UNSET:
            field_dict["pointsExpiryDate"] = points_expiry_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        member_id = UUID(d.pop("memberId"))




        current_points = d.pop("currentPoints")

        lifetime_points = d.pop("lifetimePoints")

        def _parse_points_expiry_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                points_expiry_date_type_0 = datetime.date.fromisoformat(data)



                return points_expiry_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        points_expiry_date = _parse_points_expiry_date(d.pop("pointsExpiryDate", UNSET))


        integration_loyalty_dto = cls(
            member_id=member_id,
            current_points=current_points,
            lifetime_points=lifetime_points,
            points_expiry_date=points_expiry_date,
        )

        return integration_loyalty_dto

