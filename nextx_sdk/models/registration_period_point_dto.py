from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="RegistrationPeriodPointDto")



@_attrs_define
class RegistrationPeriodPointDto:
    

    period: None | str
    """ Kỳ """
    start: datetime.date
    """ Giờ bắt đầu """
    end: datetime.date
    """ Giờ kết thúc """
    new_members: int
    """ Hội viên mới """





    def to_dict(self) -> dict[str, Any]:
        period: None | str
        period = self.period

        start = self.start.isoformat()

        end = self.end.isoformat()

        new_members = self.new_members


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "period": period,
            "start": start,
            "end": end,
            "newMembers": new_members,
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




        new_members = d.pop("newMembers")

        registration_period_point_dto = cls(
            period=period,
            start=start,
            end=end,
            new_members=new_members,
        )

        return registration_period_point_dto

