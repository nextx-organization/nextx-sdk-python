from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="RentalStockMovementDto")



@_attrs_define
class RentalStockMovementDto:
    

    id: UUID
    """ Id bản ghi """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    branch_id: UUID
    """ Id chi nhánh """
    rental_item_type_id: UUID
    """ Id loại đồ cho thuê """
    item_type_name: None | str
    """ Tên loại đồ cho thuê """
    category: None | str
    """ Nhóm phân loại """
    movement_type: None | str
    """ Loại biến động: `IN`, `OUT`, `RENT`, `RETURN`, `LOST`, `ADJUST`, `MAINTENANCE_OUT`, `MAINTENANCE_IN` """
    quantity: int
    """ Số lượng """
    created_by: UUID
    """ Id người tạo """
    movement_date: datetime.date | None | Unset = UNSET
    """ Ngày biến động """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    reason_code: None | str | Unset = UNSET
    """ Mã lý do """
    supplier: None | str | Unset = UNSET
    """ Nhà cung cấp """
    unit_price: float | None | Unset = UNSET
    """ Đơn giá, VND """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    ref_type: None | str | Unset = UNSET
    """ Loại chứng từ gốc """
    ref_id: None | Unset | UUID = UNSET
    """ Id chứng từ gốc """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        created_at = self.created_at.isoformat()

        branch_id = str(self.branch_id)

        rental_item_type_id = str(self.rental_item_type_id)

        item_type_name: None | str
        item_type_name = self.item_type_name

        category: None | str
        category = self.category

        movement_type: None | str
        movement_type = self.movement_type

        quantity = self.quantity

        created_by = str(self.created_by)

        movement_date: None | str | Unset
        if isinstance(self.movement_date, Unset):
            movement_date = UNSET
        elif isinstance(self.movement_date, datetime.date):
            movement_date = self.movement_date.isoformat()
        else:
            movement_date = self.movement_date

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        reason_code: None | str | Unset
        if isinstance(self.reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = self.reason_code

        supplier: None | str | Unset
        if isinstance(self.supplier, Unset):
            supplier = UNSET
        else:
            supplier = self.supplier

        unit_price: float | None | Unset
        if isinstance(self.unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = self.unit_price

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        ref_type: None | str | Unset
        if isinstance(self.ref_type, Unset):
            ref_type = UNSET
        else:
            ref_type = self.ref_type

        ref_id: None | str | Unset
        if isinstance(self.ref_id, Unset):
            ref_id = UNSET
        elif isinstance(self.ref_id, UUID):
            ref_id = str(self.ref_id)
        else:
            ref_id = self.ref_id

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "createdAt": created_at,
            "branchId": branch_id,
            "rentalItemTypeId": rental_item_type_id,
            "itemTypeName": item_type_name,
            "category": category,
            "movementType": movement_type,
            "quantity": quantity,
            "createdBy": created_by,
        })
        if movement_date is not UNSET:
            field_dict["movementDate"] = movement_date
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if note is not UNSET:
            field_dict["note"] = note
        if ref_type is not UNSET:
            field_dict["refType"] = ref_type
        if ref_id is not UNSET:
            field_dict["refId"] = ref_id
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        branch_id = UUID(d.pop("branchId"))




        rental_item_type_id = UUID(d.pop("rentalItemTypeId"))




        def _parse_item_type_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_type_name = _parse_item_type_name(d.pop("itemTypeName"))


        def _parse_category(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category = _parse_category(d.pop("category"))


        def _parse_movement_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        movement_type = _parse_movement_type(d.pop("movementType"))


        quantity = d.pop("quantity")

        created_by = UUID(d.pop("createdBy"))




        def _parse_movement_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                movement_date_type_0 = datetime.date.fromisoformat(data)



                return movement_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        movement_date = _parse_movement_date(d.pop("movementDate", UNSET))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_reason_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason_code = _parse_reason_code(d.pop("reasonCode", UNSET))


        def _parse_supplier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier = _parse_supplier(d.pop("supplier", UNSET))


        def _parse_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_price = _parse_unit_price(d.pop("unitPrice", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_ref_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_type = _parse_ref_type(d.pop("refType", UNSET))


        def _parse_ref_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ref_id_type_0 = UUID(data)



                return ref_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        ref_id = _parse_ref_id(d.pop("refId", UNSET))


        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        rental_stock_movement_dto = cls(
            id=id,
            created_at=created_at,
            branch_id=branch_id,
            rental_item_type_id=rental_item_type_id,
            item_type_name=item_type_name,
            category=category,
            movement_type=movement_type,
            quantity=quantity,
            created_by=created_by,
            movement_date=movement_date,
            branch_name=branch_name,
            reason_code=reason_code,
            supplier=supplier,
            unit_price=unit_price,
            note=note,
            ref_type=ref_type,
            ref_id=ref_id,
            created_by_name=created_by_name,
        )

        return rental_stock_movement_dto

