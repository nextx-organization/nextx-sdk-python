from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="CheckinPeriodPointDto")



@_attrs_define
class CheckinPeriodPointDto:
    

    period: None | str
    """ Kỳ """
    start: datetime.date
    """ Giờ bắt đầu """
    end: datetime.date
    """ Giờ kết thúc """
    total: int
    """ Tổng cộng """
    valid: int
    invalid: int





    def to_dict(self) -> dict[str, Any]:
        period: None | str
        period = self.period

        start = self.start.isoformat()

        end = self.end.isoformat()

        total = self.total

        valid = self.valid

        invalid = self.invalid


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "period": period,
            "start": start,
            "end": end,
            "total": total,
            "valid": valid,
            "invalid": invalid,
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


        start = datetime.date.fromisoformat(d.pop("start"))




        end = datetime.date.fromisoformat(d.pop("end"))




        total = d.pop("total")

        valid = d.pop("valid")

        invalid = d.pop("invalid")

        checkin_period_point_dto = cls(
            period=period,
            start=start,
            end=end,
            total=total,
            valid=valid,
            invalid=invalid,
        )

        return checkin_period_point_dto

