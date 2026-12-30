from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.budget_month_amount_dto import BudgetMonthAmountDto
  from ..models.budget_plan_list_item_dto import BudgetPlanListItemDto
  from ..models.budget_unmapped_section_dto import BudgetUnmappedSectionDto
  from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto
  from ..models.budget_vs_actual_section_dto import BudgetVsActualSectionDto





T = TypeVar("T", bound="BudgetVsActualReportDto")



@_attrs_define
class BudgetVsActualReportDto:
    

    plan: BudgetPlanListItemDto | Unset = UNSET
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    period: None | str | Unset = UNSET
    """ Kỳ """
    from_month: int | Unset = UNSET
    """ Từ tháng """
    to_month: int | Unset = UNSET
    """ Đến tháng """
    income: BudgetVsActualSectionDto | Unset = UNSET
    expense: BudgetVsActualSectionDto | Unset = UNSET
    net: BudgetVsActualFiguresDto | Unset = UNSET
    net_months: list[BudgetMonthAmountDto] | None | Unset = UNSET
    """ Thu trừ chi theo tháng """
    unmapped: BudgetUnmappedSectionDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_plan_list_item_dto import BudgetPlanListItemDto # noqa: PLC0415
        from ..models.budget_unmapped_section_dto import BudgetUnmappedSectionDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        from ..models.budget_vs_actual_section_dto import BudgetVsActualSectionDto # noqa: PLC0415
        plan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.to_dict()

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        period: None | str | Unset
        if isinstance(self.period, Unset):
            period = UNSET
        else:
            period = self.period

        from_month = self.from_month

        to_month = self.to_month

        income: dict[str, Any] | Unset = UNSET
        if not isinstance(self.income, Unset):
            income = self.income.to_dict()

        expense: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expense, Unset):
            expense = self.expense.to_dict()

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        net_months: list[dict[str, Any]] | None | Unset
        if isinstance(self.net_months, Unset):
            net_months = UNSET
        elif isinstance(self.net_months, list):
            net_months = []
            for net_months_type_0_item_data in self.net_months:
                net_months_type_0_item = net_months_type_0_item_data.to_dict()
                net_months.append(net_months_type_0_item)


        else:
            net_months = self.net_months

        unmapped: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unmapped, Unset):
            unmapped = self.unmapped.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if plan is not UNSET:
            field_dict["plan"] = plan
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if period is not UNSET:
            field_dict["period"] = period
        if from_month is not UNSET:
            field_dict["fromMonth"] = from_month
        if to_month is not UNSET:
            field_dict["toMonth"] = to_month
        if income is not UNSET:
            field_dict["income"] = income
        if expense is not UNSET:
            field_dict["expense"] = expense
        if net is not UNSET:
            field_dict["net"] = net
        if net_months is not UNSET:
            field_dict["netMonths"] = net_months
        if unmapped is not UNSET:
            field_dict["unmapped"] = unmapped

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_plan_list_item_dto import BudgetPlanListItemDto # noqa: PLC0415
        from ..models.budget_unmapped_section_dto import BudgetUnmappedSectionDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        from ..models.budget_vs_actual_section_dto import BudgetVsActualSectionDto # noqa: PLC0415
        d = dict(src_dict)
        _plan = d.pop("plan", UNSET)
        plan: BudgetPlanListItemDto | Unset
        if isinstance(_plan,  Unset):
            plan = UNSET
        else:
            plan = BudgetPlanListItemDto.from_dict(_plan)




        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_period(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        period = _parse_period(d.pop("period", UNSET))


        from_month = d.pop("fromMonth", UNSET)

        to_month = d.pop("toMonth", UNSET)

        _income = d.pop("income", UNSET)
        income: BudgetVsActualSectionDto | Unset
        if isinstance(_income,  Unset):
            income = UNSET
        else:
            income = BudgetVsActualSectionDto.from_dict(_income)




        _expense = d.pop("expense", UNSET)
        expense: BudgetVsActualSectionDto | Unset
        if isinstance(_expense,  Unset):
            expense = UNSET
        else:
            expense = BudgetVsActualSectionDto.from_dict(_expense)




        _net = d.pop("net", UNSET)
        net: BudgetVsActualFiguresDto | Unset
        if isinstance(_net,  Unset):
            net = UNSET
        else:
            net = BudgetVsActualFiguresDto.from_dict(_net)




        def _parse_net_months(data: object) -> list[BudgetMonthAmountDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                net_months_type_0 = []
                _net_months_type_0 = data
                for net_months_type_0_item_data in (_net_months_type_0):
                    net_months_type_0_item = BudgetMonthAmountDto.from_dict(net_months_type_0_item_data)



                    net_months_type_0.append(net_months_type_0_item)

                return net_months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetMonthAmountDto] | None | Unset, data)

        net_months = _parse_net_months(d.pop("netMonths", UNSET))


        _unmapped = d.pop("unmapped", UNSET)
        unmapped: BudgetUnmappedSectionDto | Unset
        if isinstance(_unmapped,  Unset):
            unmapped = UNSET
        else:
            unmapped = BudgetUnmappedSectionDto.from_dict(_unmapped)




        budget_vs_actual_report_dto = cls(
            plan=plan,
            branch_id=branch_id,
            period=period,
            from_month=from_month,
            to_month=to_month,
            income=income,
            expense=expense,
            net=net,
            net_months=net_months,
            unmapped=unmapped,
        )

        return budget_vs_actual_report_dto

