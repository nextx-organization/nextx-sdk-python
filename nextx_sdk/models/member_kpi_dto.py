from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MemberKpiDto")



@_attrs_define
class MemberKpiDto:
    

    today: int
    """ Hôm nay """
    mtd: int
    """ Từ đầu tháng """
    growth_percent: float | None | Unset = UNSET
    """ Tăng trưởng, % """





    def to_dict(self) -> dict[str, Any]:
        today = self.today

        mtd = self.mtd

        growth_percent: float | None | Unset
        if isinstance(self.growth_percent, Unset):
            growth_percent = UNSET
        else:
            growth_percent = self.growth_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "today": today,
            "mtd": mtd,
        })
        if growth_percent is not UNSET:
            field_dict["growthPercent"] = growth_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        today = d.pop("today")

        mtd = d.pop("mtd")

        def _parse_growth_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        growth_percent = _parse_growth_percent(d.pop("growthPercent", UNSET))


        member_kpi_dto = cls(
            today=today,
            mtd=mtd,
            growth_percent=growth_percent,
        )

        return member_kpi_dto

