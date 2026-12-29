from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PurchaseOrderListSummaryDto")



@_attrs_define
class PurchaseOrderListSummaryDto:
    

    total_amount: float | Unset = UNSET
    """ Tổng tiền, VND """
    total_paid: float | Unset = UNSET
    """ Tổng đã trả, VND """
    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """





    def to_dict(self) -> dict[str, Any]:
        total_amount = self.total_amount

        total_paid = self.total_paid

        total_debt = self.total_debt


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if total_paid is not UNSET:
            field_dict["totalPaid"] = total_paid
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_amount = d.pop("totalAmount", UNSET)

        total_paid = d.pop("totalPaid", UNSET)

        total_debt = d.pop("totalDebt", UNSET)

        purchase_order_list_summary_dto = cls(
            total_amount=total_amount,
            total_paid=total_paid,
            total_debt=total_debt,
        )

        return purchase_order_list_summary_dto

