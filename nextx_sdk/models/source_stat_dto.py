from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SourceStatDto")



@_attrs_define
class SourceStatDto:
    

    source: None | str | Unset = UNSET
    """ Nguồn """
    room_nights: int | Unset = UNSET
    """ Số đêm phòng """
    revenue: float | Unset = UNSET
    """ Doanh thu, VND """





    def to_dict(self) -> dict[str, Any]:
        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        room_nights = self.room_nights

        revenue = self.revenue


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if source is not UNSET:
            field_dict["source"] = source
        if room_nights is not UNSET:
            field_dict["roomNights"] = room_nights
        if revenue is not UNSET:
            field_dict["revenue"] = revenue

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        room_nights = d.pop("roomNights", UNSET)

        revenue = d.pop("revenue", UNSET)

        source_stat_dto = cls(
            source=source,
            room_nights=room_nights,
            revenue=revenue,
        )

        return source_stat_dto

