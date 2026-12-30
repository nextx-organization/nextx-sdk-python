from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DailyPointDto")



@_attrs_define
class DailyPointDto:
    

    date: datetime.date | Unset = UNSET
    """ Ngày """
    count: int | Unset = UNSET
    """ Số lượng """
    issued_count: int | Unset = UNSET
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    tax_amount: float | Unset = UNSET
    """ Tiền thuế, VND """





    def to_dict(self) -> dict[str, Any]:
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        count = self.count

        issued_count = self.issued_count

        amount = self.amount

        tax_amount = self.tax_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if count is not UNSET:
            field_dict["count"] = count
        if issued_count is not UNSET:
            field_dict["issuedCount"] = issued_count
        if amount is not UNSET:
            field_dict["amount"] = amount
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




        count = d.pop("count", UNSET)

        issued_count = d.pop("issuedCount", UNSET)

        amount = d.pop("amount", UNSET)

        tax_amount = d.pop("taxAmount", UNSET)

        daily_point_dto = cls(
            date=date,
            count=count,
            issued_count=issued_count,
            amount=amount,
            tax_amount=tax_amount,
        )

        return daily_point_dto

