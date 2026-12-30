from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="SupportDayDto")



@_attrs_define
class SupportDayDto:
    

    day: datetime.date | Unset = UNSET
    """ Ngày """
    created: int | Unset = UNSET
    """ Số đã tạo """
    resolved: int | Unset = UNSET
    """ Số phiếu đã xử lý """





    def to_dict(self) -> dict[str, Any]:
        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.isoformat()

        created = self.created

        resolved = self.resolved


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if day is not UNSET:
            field_dict["day"] = day
        if created is not UNSET:
            field_dict["created"] = created
        if resolved is not UNSET:
            field_dict["resolved"] = resolved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _day = d.pop("day", UNSET)
        day: datetime.date | Unset
        if isinstance(_day,  Unset):
            day = UNSET
        else:
            day = datetime.date.fromisoformat(_day)




        created = d.pop("created", UNSET)

        resolved = d.pop("resolved", UNSET)

        support_day_dto = cls(
            day=day,
            created=created,
            resolved=resolved,
        )

        return support_day_dto

