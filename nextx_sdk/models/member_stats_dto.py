from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MemberStatsDto")



@_attrs_define
class MemberStatsDto:
    

    total: int
    """ Tổng cộng """
    joined_today: int
    active: int
    """ Số đang hoạt động """
    expiring_soon: int
    no_contract: int





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        joined_today = self.joined_today

        active = self.active

        expiring_soon = self.expiring_soon

        no_contract = self.no_contract


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "total": total,
            "joinedToday": joined_today,
            "active": active,
            "expiringSoon": expiring_soon,
            "noContract": no_contract,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total")

        joined_today = d.pop("joinedToday")

        active = d.pop("active")

        expiring_soon = d.pop("expiringSoon")

        no_contract = d.pop("noContract")

        member_stats_dto = cls(
            total=total,
            joined_today=joined_today,
            active=active,
            expiring_soon=expiring_soon,
            no_contract=no_contract,
        )

        return member_stats_dto

