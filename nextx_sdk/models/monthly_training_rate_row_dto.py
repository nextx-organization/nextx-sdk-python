from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MonthlyTrainingRateRowDto")



@_attrs_define
class MonthlyTrainingRateRowDto:
    

    month: int
    """ Tháng, 1 đến 12 """
    active_members: int
    """ Số hội viên đang hoạt động """
    trained_members: int
    """ Số hội viên có đi tập """
    rate: float
    """ Tỷ lệ """





    def to_dict(self) -> dict[str, Any]:
        month = self.month

        active_members = self.active_members

        trained_members = self.trained_members

        rate = self.rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "month": month,
            "activeMembers": active_members,
            "trainedMembers": trained_members,
            "rate": rate,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        month = d.pop("month")

        active_members = d.pop("activeMembers")

        trained_members = d.pop("trainedMembers")

        rate = d.pop("rate")

        monthly_training_rate_row_dto = cls(
            month=month,
            active_members=active_members,
            trained_members=trained_members,
            rate=rate,
        )

        return monthly_training_rate_row_dto

