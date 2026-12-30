from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SupplierListSummaryDto")



@_attrs_define
class SupplierListSummaryDto:
    

    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """
    total_purchase: float | Unset = UNSET
    """ Tổng tiền mua, VND """
    po_count: int | Unset = UNSET
    """ Số đơn mua """





    def to_dict(self) -> dict[str, Any]:
        total_debt = self.total_debt

        total_purchase = self.total_purchase

        po_count = self.po_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if total_purchase is not UNSET:
            field_dict["totalPurchase"] = total_purchase
        if po_count is not UNSET:
            field_dict["poCount"] = po_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_debt = d.pop("totalDebt", UNSET)

        total_purchase = d.pop("totalPurchase", UNSET)

        po_count = d.pop("poCount", UNSET)

        supplier_list_summary_dto = cls(
            total_debt=total_debt,
            total_purchase=total_purchase,
            po_count=po_count,
        )

        return supplier_list_summary_dto

