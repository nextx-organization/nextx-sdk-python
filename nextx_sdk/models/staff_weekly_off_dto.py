from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="StaffWeeklyOffDto")



@_attrs_define
class StaffWeeklyOffDto:
    

    week_off_dows: list[int] | None
    source: None | str
    """ Nguồn """
    year: int
    """ Năm """
    managed_by_hr: bool
    managed_reason: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        week_off_dows: list[int] | None
        if isinstance(self.week_off_dows, list):
            week_off_dows = self.week_off_dows


        else:
            week_off_dows = self.week_off_dows

        source: None | str
        source = self.source

        year = self.year

        managed_by_hr = self.managed_by_hr

        managed_reason: None | str | Unset
        if isinstance(self.managed_reason, Unset):
            managed_reason = UNSET
        else:
            managed_reason = self.managed_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "weekOffDows": week_off_dows,
            "source": source,
            "year": year,
            "managedByHr": managed_by_hr,
        })
        if managed_reason is not UNSET:
            field_dict["managedReason"] = managed_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_week_off_dows(data: object) -> list[int] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                week_off_dows_type_0 = cast(list[int], data)

                return week_off_dows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None, data)

        week_off_dows = _parse_week_off_dows(d.pop("weekOffDows"))


        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))


        year = d.pop("year")

        managed_by_hr = d.pop("managedByHr")

        def _parse_managed_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        managed_reason = _parse_managed_reason(d.pop("managedReason", UNSET))


        staff_weekly_off_dto = cls(
            week_off_dows=week_off_dows,
            source=source,
            year=year,
            managed_by_hr=managed_by_hr,
            managed_reason=managed_reason,
        )

        return staff_weekly_off_dto

