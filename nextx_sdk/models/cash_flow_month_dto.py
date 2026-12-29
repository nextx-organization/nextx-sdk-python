from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CashFlowMonthDto")



@_attrs_define
class CashFlowMonthDto:
    

    month: datetime.date | Unset = UNSET
    """ Tháng, 1 đến 12 """
    opening: float | Unset = UNSET
    """ Đầu kỳ, VND """
    receivables_due: float | Unset = UNSET
    """ Phải thu đến hạn, VND """
    crm_expected: float | Unset = UNSET
    """ Dự thu từ hợp đồng CRM, VND """
    plan_income: float | Unset = UNSET
    """ Thu theo kế hoạch, VND """
    inflow: float | Unset = UNSET
    """ Tiền vào, VND """
    payables_due: float | Unset = UNSET
    """ Phải trả đến hạn, VND """
    statutory_due: float | Unset = UNSET
    """ Thuế và bảo hiểm đến hạn, VND """
    plan_expense: float | Unset = UNSET
    """ Chi theo kế hoạch, VND """
    outflow: float | Unset = UNSET
    """ Tiền ra, VND """
    net: float | Unset = UNSET
    """ Thu trừ chi """
    closing: float | Unset = UNSET
    """ Cuối kỳ, VND """





    def to_dict(self) -> dict[str, Any]:
        month: str | Unset = UNSET
        if not isinstance(self.month, Unset):
            month = self.month.isoformat()

        opening = self.opening

        receivables_due = self.receivables_due

        crm_expected = self.crm_expected

        plan_income = self.plan_income

        inflow = self.inflow

        payables_due = self.payables_due

        statutory_due = self.statutory_due

        plan_expense = self.plan_expense

        outflow = self.outflow

        net = self.net

        closing = self.closing


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if month is not UNSET:
            field_dict["month"] = month
        if opening is not UNSET:
            field_dict["opening"] = opening
        if receivables_due is not UNSET:
            field_dict["receivablesDue"] = receivables_due
        if crm_expected is not UNSET:
            field_dict["crmExpected"] = crm_expected
        if plan_income is not UNSET:
            field_dict["planIncome"] = plan_income
        if inflow is not UNSET:
            field_dict["inflow"] = inflow
        if payables_due is not UNSET:
            field_dict["payablesDue"] = payables_due
        if statutory_due is not UNSET:
            field_dict["statutoryDue"] = statutory_due
        if plan_expense is not UNSET:
            field_dict["planExpense"] = plan_expense
        if outflow is not UNSET:
            field_dict["outflow"] = outflow
        if net is not UNSET:
            field_dict["net"] = net
        if closing is not UNSET:
            field_dict["closing"] = closing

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




        opening = d.pop("opening", UNSET)

        receivables_due = d.pop("receivablesDue", UNSET)

        crm_expected = d.pop("crmExpected", UNSET)

        plan_income = d.pop("planIncome", UNSET)

        inflow = d.pop("inflow", UNSET)

        payables_due = d.pop("payablesDue", UNSET)

        statutory_due = d.pop("statutoryDue", UNSET)

        plan_expense = d.pop("planExpense", UNSET)

        outflow = d.pop("outflow", UNSET)

        net = d.pop("net", UNSET)

        closing = d.pop("closing", UNSET)

        cash_flow_month_dto = cls(
            month=month,
            opening=opening,
            receivables_due=receivables_due,
            crm_expected=crm_expected,
            plan_income=plan_income,
            inflow=inflow,
            payables_due=payables_due,
            statutory_due=statutory_due,
            plan_expense=plan_expense,
            outflow=outflow,
            net=net,
            closing=closing,
        )

        return cash_flow_month_dto

