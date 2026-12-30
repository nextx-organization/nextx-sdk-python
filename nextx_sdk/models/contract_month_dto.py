from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ContractMonthDto")



@_attrs_define
class ContractMonthDto:
    

    month: datetime.date | Unset = UNSET
    """ Ngày đầu tháng """
    new: int | Unset = UNSET
    """ Số hợp đồng mới """
    value: float | Unset = UNSET
    """ Giá trị hợp đồng mới, VND """





    def to_dict(self) -> dict[str, Any]:
        month: str | Unset = UNSET
        if not isinstance(self.month, Unset):
            month = self.month.isoformat()

        new = self.new

        value = self.value


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if month is not UNSET:
            field_dict["month"] = month
        if new is not UNSET:
            field_dict["new"] = new
        if value is not UNSET:
            field_dict["value"] = value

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




        new = d.pop("new", UNSET)

        value = d.pop("value", UNSET)

        contract_month_dto = cls(
            month=month,
            new=new,
            value=value,
        )

        return contract_month_dto

