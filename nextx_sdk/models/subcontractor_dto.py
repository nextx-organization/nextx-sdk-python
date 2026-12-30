from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SubcontractorDto")



@_attrs_define
class SubcontractorDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    supplier_id: UUID | Unset = UNSET
    """ Id nhà cung cấp """
    supplier_name: None | str | Unset = UNSET
    """ Tên nhà cung cấp """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    warehouse_id: UUID | Unset = UNSET
    """ Id kho """
    allowed_loss_pct: float | Unset = UNSET
    """ Hao hụt cho phép, % """
    lead_time_days: int | Unset = UNSET
    """ Số ngày gia công """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    open_orders: int | Unset = UNSET
    """ Số lệnh chưa xong """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        supplier_id: str | Unset = UNSET
        if not isinstance(self.supplier_id, Unset):
            supplier_id = str(self.supplier_id)

        supplier_name: None | str | Unset
        if isinstance(self.supplier_name, Unset):
            supplier_name = UNSET
        else:
            supplier_name = self.supplier_name

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        warehouse_id: str | Unset = UNSET
        if not isinstance(self.warehouse_id, Unset):
            warehouse_id = str(self.warehouse_id)

        allowed_loss_pct = self.allowed_loss_pct

        lead_time_days = self.lead_time_days

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        is_active = self.is_active

        open_orders = self.open_orders


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if warehouse_id is not UNSET:
            field_dict["warehouseId"] = warehouse_id
        if allowed_loss_pct is not UNSET:
            field_dict["allowedLossPct"] = allowed_loss_pct
        if lead_time_days is not UNSET:
            field_dict["leadTimeDays"] = lead_time_days
        if note is not UNSET:
            field_dict["note"] = note
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if open_orders is not UNSET:
            field_dict["openOrders"] = open_orders

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _supplier_id = d.pop("supplierId", UNSET)
        supplier_id: UUID | Unset
        if isinstance(_supplier_id,  Unset):
            supplier_id = UNSET
        else:
            supplier_id = UUID(_supplier_id)




        def _parse_supplier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_name = _parse_supplier_name(d.pop("supplierName", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        _warehouse_id = d.pop("warehouseId", UNSET)
        warehouse_id: UUID | Unset
        if isinstance(_warehouse_id,  Unset):
            warehouse_id = UNSET
        else:
            warehouse_id = UUID(_warehouse_id)




        allowed_loss_pct = d.pop("allowedLossPct", UNSET)

        lead_time_days = d.pop("leadTimeDays", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        is_active = d.pop("isActive", UNSET)

        open_orders = d.pop("openOrders", UNSET)

        subcontractor_dto = cls(
            id=id,
            supplier_id=supplier_id,
            supplier_name=supplier_name,
            branch_id=branch_id,
            warehouse_id=warehouse_id,
            allowed_loss_pct=allowed_loss_pct,
            lead_time_days=lead_time_days,
            note=note,
            is_active=is_active,
            open_orders=open_orders,
        )

        return subcontractor_dto

