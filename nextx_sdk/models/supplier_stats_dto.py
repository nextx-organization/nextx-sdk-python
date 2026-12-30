from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SupplierStatsDto")



@_attrs_define
class SupplierStatsDto:
    

    total_suppliers: int | Unset = UNSET
    """ Tổng số nhà cung cấp """
    active_suppliers: int | Unset = UNSET
    """ Số nhà cung cấp đang hoạt động """
    new_suppliers_30_days: int | Unset = UNSET
    """ Số nhà cung cấp thêm trong 30 ngày qua """





    def to_dict(self) -> dict[str, Any]:
        total_suppliers = self.total_suppliers

        active_suppliers = self.active_suppliers

        new_suppliers_30_days = self.new_suppliers_30_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_suppliers is not UNSET:
            field_dict["totalSuppliers"] = total_suppliers
        if active_suppliers is not UNSET:
            field_dict["activeSuppliers"] = active_suppliers
        if new_suppliers_30_days is not UNSET:
            field_dict["newSuppliers30Days"] = new_suppliers_30_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_suppliers = d.pop("totalSuppliers", UNSET)

        active_suppliers = d.pop("activeSuppliers", UNSET)

        new_suppliers_30_days = d.pop("newSuppliers30Days", UNSET)

        supplier_stats_dto = cls(
            total_suppliers=total_suppliers,
            active_suppliers=active_suppliers,
            new_suppliers_30_days=new_suppliers_30_days,
        )

        return supplier_stats_dto

