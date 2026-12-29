from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ClassBookingKpiDto")



@_attrs_define
class ClassBookingKpiDto:
    

    today: int
    """ Hôm nay """
    this_week: int
    """ Trong tuần này """
    cancelled_this_week: int
    """ Số huỷ trong tuần """





    def to_dict(self) -> dict[str, Any]:
        today = self.today

        this_week = self.this_week

        cancelled_this_week = self.cancelled_this_week


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "today": today,
            "thisWeek": this_week,
            "cancelledThisWeek": cancelled_this_week,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        today = d.pop("today")

        this_week = d.pop("thisWeek")

        cancelled_this_week = d.pop("cancelledThisWeek")

        class_booking_kpi_dto = cls(
            today=today,
            this_week=this_week,
            cancelled_this_week=cancelled_this_week,
        )

        return class_booking_kpi_dto

