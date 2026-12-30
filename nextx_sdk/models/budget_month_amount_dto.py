from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BudgetMonthAmountDto")



@_attrs_define
class BudgetMonthAmountDto:
    

    month: int | Unset = UNSET
    """ Tháng, 1 đến 12 """
    plan: float | Unset = UNSET
    """ Kế hoạch """
    actual: float | Unset = UNSET
    """ Thực tế, VND """





    def to_dict(self) -> dict[str, Any]:
        month = self.month

        plan = self.plan

        actual = self.actual


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if month is not UNSET:
            field_dict["month"] = month
        if plan is not UNSET:
            field_dict["plan"] = plan
        if actual is not UNSET:
            field_dict["actual"] = actual

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        month = d.pop("month", UNSET)

        plan = d.pop("plan", UNSET)

        actual = d.pop("actual", UNSET)

        budget_month_amount_dto = cls(
            month=month,
            plan=plan,
            actual=actual,
        )

        return budget_month_amount_dto

