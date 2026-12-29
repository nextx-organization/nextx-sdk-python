from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="HeatCellDto")



@_attrs_define
class HeatCellDto:
    

    dow: int | Unset = UNSET
    hour: int | Unset = UNSET
    """ Giờ trong ngày, 0 đến 23 """
    count: int | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        dow = self.dow

        hour = self.hour

        count = self.count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if dow is not UNSET:
            field_dict["dow"] = dow
        if hour is not UNSET:
            field_dict["hour"] = hour
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dow = d.pop("dow", UNSET)

        hour = d.pop("hour", UNSET)

        count = d.pop("count", UNSET)

        heat_cell_dto = cls(
            dow=dow,
            hour=hour,
            count=count,
        )

        return heat_cell_dto

