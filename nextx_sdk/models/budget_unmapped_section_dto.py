from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.budget_month_amount_dto import BudgetMonthAmountDto
  from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto





T = TypeVar("T", bound="BudgetUnmappedSectionDto")



@_attrs_define
class BudgetUnmappedSectionDto:
    

    income: BudgetVsActualFiguresDto | Unset = UNSET
    expense: BudgetVsActualFiguresDto | Unset = UNSET
    income_months: list[BudgetMonthAmountDto] | None | Unset = UNSET
    """ Thu nhập theo tháng """
    expense_months: list[BudgetMonthAmountDto] | None | Unset = UNSET
    """ Chi phí theo tháng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        income: dict[str, Any] | Unset = UNSET
        if not isinstance(self.income, Unset):
            income = self.income.to_dict()

        expense: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expense, Unset):
            expense = self.expense.to_dict()

        income_months: list[dict[str, Any]] | None | Unset
        if isinstance(self.income_months, Unset):
            income_months = UNSET
        elif isinstance(self.income_months, list):
            income_months = []
            for income_months_type_0_item_data in self.income_months:
                income_months_type_0_item = income_months_type_0_item_data.to_dict()
                income_months.append(income_months_type_0_item)


        else:
            income_months = self.income_months

        expense_months: list[dict[str, Any]] | None | Unset
        if isinstance(self.expense_months, Unset):
            expense_months = UNSET
        elif isinstance(self.expense_months, list):
            expense_months = []
            for expense_months_type_0_item_data in self.expense_months:
                expense_months_type_0_item = expense_months_type_0_item_data.to_dict()
                expense_months.append(expense_months_type_0_item)


        else:
            expense_months = self.expense_months


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if income is not UNSET:
            field_dict["income"] = income
        if expense is not UNSET:
            field_dict["expense"] = expense
        if income_months is not UNSET:
            field_dict["incomeMonths"] = income_months
        if expense_months is not UNSET:
            field_dict["expenseMonths"] = expense_months

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        d = dict(src_dict)
        _income = d.pop("income", UNSET)
        income: BudgetVsActualFiguresDto | Unset
        if isinstance(_income,  Unset):
            income = UNSET
        else:
            income = BudgetVsActualFiguresDto.from_dict(_income)




        _expense = d.pop("expense", UNSET)
        expense: BudgetVsActualFiguresDto | Unset
        if isinstance(_expense,  Unset):
            expense = UNSET
        else:
            expense = BudgetVsActualFiguresDto.from_dict(_expense)




        def _parse_income_months(data: object) -> list[BudgetMonthAmountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                income_months_type_0 = []
                _income_months_type_0 = data
                for income_months_type_0_item_data in (_income_months_type_0):
                    income_months_type_0_item = BudgetMonthAmountDto.from_dict(income_months_type_0_item_data)



                    income_months_type_0.append(income_months_type_0_item)

                return income_months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetMonthAmountDto] | None | Unset, data)

        income_months = _parse_income_months(d.pop("incomeMonths", UNSET))


        def _parse_expense_months(data: object) -> list[BudgetMonthAmountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expense_months_type_0 = []
                _expense_months_type_0 = data
                for expense_months_type_0_item_data in (_expense_months_type_0):
                    expense_months_type_0_item = BudgetMonthAmountDto.from_dict(expense_months_type_0_item_data)



                    expense_months_type_0.append(expense_months_type_0_item)

                return expense_months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetMonthAmountDto] | None | Unset, data)

        expense_months = _parse_expense_months(d.pop("expenseMonths", UNSET))


        budget_unmapped_section_dto = cls(
            income=income,
            expense=expense,
            income_months=income_months,
            expense_months=expense_months,
        )

        return budget_unmapped_section_dto

