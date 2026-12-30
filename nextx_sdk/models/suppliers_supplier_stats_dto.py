from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SuppliersSupplierStatsDto")



@_attrs_define
class SuppliersSupplierStatsDto:
    

    total_suppliers: int | Unset = UNSET
    """ Tổng số nhà cung cấp """
    active_suppliers: int | Unset = UNSET
    """ Số nhà cung cấp đang hoạt động """
    new_suppliers_30_days: int | Unset = UNSET
    """ Số nhà cung cấp thêm trong 30 ngày qua """
    purchase_this_month: float | Unset = UNSET
    """ Giá trị mua hàng trong tháng, VND """





    def to_dict(self) -> dict[str, Any]:
        total_suppliers = self.total_suppliers

        active_suppliers = self.active_suppliers

        new_suppliers_30_days = self.new_suppliers_30_days

        purchase_this_month = self.purchase_this_month


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_suppliers is not UNSET:
            field_dict["totalSuppliers"] = total_suppliers
        if active_suppliers is not UNSET:
            field_dict["activeSuppliers"] = active_suppliers
        if new_suppliers_30_days is not UNSET:
            field_dict["newSuppliers30Days"] = new_suppliers_30_days
        if purchase_this_month is not UNSET:
            field_dict["purchaseThisMonth"] = purchase_this_month

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_suppliers = d.pop("totalSuppliers", UNSET)

        active_suppliers = d.pop("activeSuppliers", UNSET)

        new_suppliers_30_days = d.pop("newSuppliers30Days", UNSET)

        purchase_this_month = d.pop("purchaseThisMonth", UNSET)

        suppliers_supplier_stats_dto = cls(
            total_suppliers=total_suppliers,
            active_suppliers=active_suppliers,
            new_suppliers_30_days=new_suppliers_30_days,
            purchase_this_month=purchase_this_month,
        )

        return suppliers_supplier_stats_dto

