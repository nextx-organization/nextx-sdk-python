from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PtCheckinKpiDto")



@_attrs_define
class PtCheckinKpiDto:
    

    today: int
    """ Hôm nay """
    mtd: int
    """ Từ đầu tháng """
    completion_rate: float
    """ Tỷ lệ hoàn tất, % """





    def to_dict(self) -> dict[str, Any]:
        today = self.today

        mtd = self.mtd

        completion_rate = self.completion_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "today": today,
            "mtd": mtd,
            "completionRate": completion_rate,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        today = d.pop("today")

        mtd = d.pop("mtd")

        completion_rate = d.pop("completionRate")

        pt_checkin_kpi_dto = cls(
            today=today,
            mtd=mtd,
            completion_rate=completion_rate,
        )

        return pt_checkin_kpi_dto

