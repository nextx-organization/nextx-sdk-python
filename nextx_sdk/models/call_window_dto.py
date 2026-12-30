from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="CallWindowDto")



@_attrs_define
class CallWindowDto:
    

    start: None | str
    """ Giờ bắt đầu """
    end: None | str
    """ Giờ kết thúc """
    days: list[int] | None
    """ Các ngày trong tuần """





    def to_dict(self) -> dict[str, Any]:
        start: None | str
        start = self.start

        end: None | str
        end = self.end

        days: list[int] | None
        if isinstance(self.days, list):
            days = self.days


        else:
            days = self.days


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "start": start,
            "end": end,
            "days": days,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_start(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        start = _parse_start(d.pop("start"))


        def _parse_end(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end = _parse_end(d.pop("end"))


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


        call_window_dto = cls(
            start=start,
            end=end,
            days=days,
        )

        return call_window_dto

