from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AppointmentStatsDto")



@_attrs_define
class AppointmentStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    today: int | Unset = UNSET
    """ Hôm nay """
    confirmed: int | Unset = UNSET
    """ Số đã xác nhận """
    pending: int | Unset = UNSET
    """ Số đang chờ """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        today = self.today

        confirmed = self.confirmed

        pending = self.pending


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if today is not UNSET:
            field_dict["today"] = today
        if confirmed is not UNSET:
            field_dict["confirmed"] = confirmed
        if pending is not UNSET:
            field_dict["pending"] = pending

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        today = d.pop("today", UNSET)

        confirmed = d.pop("confirmed", UNSET)

        pending = d.pop("pending", UNSET)

        appointment_stats_dto = cls(
            total=total,
            today=today,
            confirmed=confirmed,
            pending=pending,
        )

        return appointment_stats_dto

