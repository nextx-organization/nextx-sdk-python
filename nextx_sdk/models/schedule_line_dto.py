from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ScheduleLineDto")



@_attrs_define
class ScheduleLineDto:
    

    no: int | Unset = UNSET
    """ Số thứ tự """
    due_date: datetime.date | Unset = UNSET
    """ Ngày đến hạn """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    remaining: float | Unset = UNSET
    """ Còn phải thu của đợt, VND """
    status: None | str | Unset = UNSET
    """ Tình trạng: `collected` đã thu đủ, `overdue` quá hạn, `upcoming` chưa tới hạn """
    days_left: int | Unset = UNSET
    """ Số ngày còn lại, số âm là quá hạn """





    def to_dict(self) -> dict[str, Any]:
        no = self.no

        due_date: str | Unset = UNSET
        if not isinstance(self.due_date, Unset):
            due_date = self.due_date.isoformat()

        amount = self.amount

        remaining = self.remaining

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        days_left = self.days_left


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if no is not UNSET:
            field_dict["no"] = no
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if status is not UNSET:
            field_dict["status"] = status
        if days_left is not UNSET:
            field_dict["daysLeft"] = days_left

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        no = d.pop("no", UNSET)

        _due_date = d.pop("dueDate", UNSET)
        due_date: datetime.date | Unset
        if isinstance(_due_date,  Unset):
            due_date = UNSET
        else:
            due_date = datetime.date.fromisoformat(_due_date)




        amount = d.pop("amount", UNSET)

        remaining = d.pop("remaining", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        days_left = d.pop("daysLeft", UNSET)

        schedule_line_dto = cls(
            no=no,
            due_date=due_date,
            amount=amount,
            remaining=remaining,
            status=status,
            days_left=days_left,
        )

        return schedule_line_dto

