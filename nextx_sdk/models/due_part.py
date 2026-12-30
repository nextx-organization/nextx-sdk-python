from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DuePart")



@_attrs_define
class DuePart:
    

    period_no: int | Unset = UNSET
    """ Kỳ thứ """
    due_date: datetime.date | None | Unset = UNSET
    """ Ngày đến hạn """
    principal: float | Unset = UNSET
    """ Tiền gốc, VND """
    interest: float | Unset = UNSET
    """ Tiền lãi, VND """
    amount: float | Unset = UNSET
    """ Số tiền, VND """





    def to_dict(self) -> dict[str, Any]:
        period_no = self.period_no

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        principal = self.principal

        interest = self.interest

        amount = self.amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if period_no is not UNSET:
            field_dict["periodNo"] = period_no
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if principal is not UNSET:
            field_dict["principal"] = principal
        if interest is not UNSET:
            field_dict["interest"] = interest
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period_no = d.pop("periodNo", UNSET)

        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("dueDate", UNSET))


        principal = d.pop("principal", UNSET)

        interest = d.pop("interest", UNSET)

        amount = d.pop("amount", UNSET)

        due_part = cls(
            period_no=period_no,
            due_date=due_date,
            principal=principal,
            interest=interest,
            amount=amount,
        )

        return due_part

