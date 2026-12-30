from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WarehousePlanDto")



@_attrs_define
class WarehousePlanDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    warehouse_id: UUID | Unset = UNSET
    """ Id kho """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    source_warehouse_id: UUID | Unset = UNSET
    """ Id kho nguồn khi chuyển hàng """
    lead_time_days: int | Unset = UNSET
    """ Số ngày chuyển hàng từ kho nguồn """
    safety_stock: float | Unset = UNSET
    """ Tồn an toàn """
    reorder_point: float | Unset = UNSET
    """ Mức tồn cần đặt thêm """
    max_qty: float | Unset = UNSET
    """ Mức tồn tối đa """
    min_transfer_qty: float | Unset = UNSET
    """ Số lượng chuyển tối thiểu """
    multiple_qty: float | Unset = UNSET
    """ Số lượng chuyển là bội số của """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        warehouse_id: str | Unset = UNSET
        if not isinstance(self.warehouse_id, Unset):
            warehouse_id = str(self.warehouse_id)

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        source_warehouse_id: str | Unset = UNSET
        if not isinstance(self.source_warehouse_id, Unset):
            source_warehouse_id = str(self.source_warehouse_id)

        lead_time_days = self.lead_time_days

        safety_stock = self.safety_stock

        reorder_point = self.reorder_point

        max_qty = self.max_qty

        min_transfer_qty = self.min_transfer_qty

        multiple_qty = self.multiple_qty


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if warehouse_id is not UNSET:
            field_dict["warehouseId"] = warehouse_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if source_warehouse_id is not UNSET:
            field_dict["sourceWarehouseId"] = source_warehouse_id
        if lead_time_days is not UNSET:
            field_dict["leadTimeDays"] = lead_time_days
        if safety_stock is not UNSET:
            field_dict["safetyStock"] = safety_stock
        if reorder_point is not UNSET:
            field_dict["reorderPoint"] = reorder_point
        if max_qty is not UNSET:
            field_dict["maxQty"] = max_qty
        if min_transfer_qty is not UNSET:
            field_dict["minTransferQty"] = min_transfer_qty
        if multiple_qty is not UNSET:
            field_dict["multipleQty"] = multiple_qty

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




        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        _source_warehouse_id = d.pop("sourceWarehouseId", UNSET)
        source_warehouse_id: UUID | Unset
        if isinstance(_source_warehouse_id,  Unset):
            source_warehouse_id = UNSET
        else:
            source_warehouse_id = UUID(_source_warehouse_id)




        lead_time_days = d.pop("leadTimeDays", UNSET)

        safety_stock = d.pop("safetyStock", UNSET)

        reorder_point = d.pop("reorderPoint", UNSET)

        max_qty = d.pop("maxQty", UNSET)

        min_transfer_qty = d.pop("minTransferQty", UNSET)

        multiple_qty = d.pop("multipleQty", UNSET)

        warehouse_plan_dto = cls(
            id=id,
            branch_id=branch_id,
            warehouse_id=warehouse_id,
            product_id=product_id,
            variant_id=variant_id,
            source_warehouse_id=source_warehouse_id,
            lead_time_days=lead_time_days,
            safety_stock=safety_stock,
            reorder_point=reorder_point,
            max_qty=max_qty,
            min_transfer_qty=min_transfer_qty,
            multiple_qty=multiple_qty,
        )

        return warehouse_plan_dto

