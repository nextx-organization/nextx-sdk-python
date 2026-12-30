from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="IntegrationLoyaltyEarnResultDto")



@_attrs_define
class IntegrationLoyaltyEarnResultDto:
    

    member_id: UUID
    """ Id hội viên """
    points_added: int
    """ Số điểm vừa cộng """
    current_points: int
    """ Điểm hiện có """
    lifetime_points: int
    """ Tổng điểm đã tích """
    source_event_id: None | str
    """ Id sự kiện bên hệ thống của bạn; dùng để tránh cộng điểm hai lần """
    is_new: bool
    """ Vừa được tạo mới """





    def to_dict(self) -> dict[str, Any]:
        member_id = str(self.member_id)

        points_added = self.points_added

        current_points = self.current_points

        lifetime_points = self.lifetime_points

        source_event_id: None | str
        source_event_id = self.source_event_id

        is_new = self.is_new


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "memberId": member_id,
            "pointsAdded": points_added,
            "currentPoints": current_points,
            "lifetimePoints": lifetime_points,
            "sourceEventId": source_event_id,
            "isNew": is_new,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        member_id = UUID(d.pop("memberId"))




        points_added = d.pop("pointsAdded")

        current_points = d.pop("currentPoints")

        lifetime_points = d.pop("lifetimePoints")

        def _parse_source_event_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_event_id = _parse_source_event_id(d.pop("sourceEventId"))


        is_new = d.pop("isNew")

        integration_loyalty_earn_result_dto = cls(
            member_id=member_id,
            points_added=points_added,
            current_points=current_points,
            lifetime_points=lifetime_points,
            source_event_id=source_event_id,
            is_new=is_new,
        )

        return integration_loyalty_earn_result_dto

