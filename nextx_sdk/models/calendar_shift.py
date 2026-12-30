from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CalendarShift")



@_attrs_define
class CalendarShift:
    

    name: None | str
    """ Tên """
    days: list[int] | None
    """ Các thứ trong tuần: `1` là thứ Hai, `7` là Chủ nhật """
    start: str | Unset = UNSET
    """ Giờ bắt đầu """
    end: str | Unset = UNSET
    """ Giờ kết thúc """
    minutes: int | Unset = UNSET
    """ Số phút """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        days: list[int] | None
        if isinstance(self.days, list):
            days = self.days


        else:
            days = self.days

        start = self.start

        end = self.end

        minutes = self.minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "days": days,
        })
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if minutes is not UNSET:
            field_dict["minutes"] = minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_days(data: object) -> list[int] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = cast(list[int], data)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None, data)

        days = _parse_days(d.pop("days"))


        start = d.pop("start", UNSET)

        end = d.pop("end", UNSET)

        minutes = d.pop("minutes", UNSET)

        calendar_shift = cls(
            name=name,
            days=days,
            start=start,
            end=end,
            minutes=minutes,
        )

        return calendar_shift

