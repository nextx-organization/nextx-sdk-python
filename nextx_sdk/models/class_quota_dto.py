from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ClassQuotaDto")



@_attrs_define
class ClassQuotaDto:
    

    period: None | str
    """ Kỳ """
    used: int
    """ Số đã dùng """
    limit: int
    """ Số bản ghi tối đa trả về """
    period_start: datetime.date
    """ Kỳ bắt đầu ngày """
    period_end: datetime.date
    """ Kỳ kết thúc ngày """
    resets_on: datetime.date
    """ Ngày tính lại từ đầu """





    def to_dict(self) -> dict[str, Any]:
        period: None | str
        period = self.period

        used = self.used

        limit = self.limit

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        resets_on = self.resets_on.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "period": period,
            "used": used,
            "limit": limit,
            "periodStart": period_start,
            "periodEnd": period_end,
            "resetsOn": resets_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_period(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        period = _parse_period(d.pop("period"))


        used = d.pop("used")

        limit = d.pop("limit")

        period_start = datetime.date.fromisoformat(d.pop("periodStart"))




        period_end = datetime.date.fromisoformat(d.pop("periodEnd"))




        resets_on = datetime.date.fromisoformat(d.pop("resetsOn"))




        class_quota_dto = cls(
            period=period,
            used=used,
            limit=limit,
            period_start=period_start,
            period_end=period_end,
            resets_on=resets_on,
        )

        return class_quota_dto

