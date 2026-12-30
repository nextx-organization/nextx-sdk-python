from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CustomerGrowthPointDto")



@_attrs_define
class CustomerGrowthPointDto:
    

    month: datetime.date | Unset = UNSET
    """ Tháng, 1 đến 12 """
    total: int | Unset = UNSET
    """ Tổng cộng """
    new: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        month: str | Unset = UNSET
        if not isinstance(self.month, Unset):
            month = self.month.isoformat()

        total = self.total

        new = self.new


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if month is not UNSET:
            field_dict["month"] = month
        if total is not UNSET:
            field_dict["total"] = total
        if new is not UNSET:
            field_dict["new"] = new

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _month = d.pop("month", UNSET)
        month: datetime.date | Unset
        if isinstance(_month,  Unset):
            month = UNSET
        else:
            month = datetime.date.fromisoformat(_month)




        total = d.pop("total", UNSET)

        new = d.pop("new", UNSET)

        customer_growth_point_dto = cls(
            month=month,
            total=total,
            new=new,
        )

        return customer_growth_point_dto

