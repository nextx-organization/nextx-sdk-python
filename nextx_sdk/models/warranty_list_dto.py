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






T = TypeVar("T", bound="WarrantyListDto")



@_attrs_define
class WarrantyListDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    warranty_code: None | str | Unset = UNSET
    """ Mã bảo hành """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    serial_number: None | str | Unset = UNSET
    """ Số sê-ri của sản phẩm """
    customer_id: UUID | Unset = UNSET
    """ Id khách hàng trong Bán hàng """
    duration_months: int | Unset = UNSET
    """ Thời hạn, tháng """
    start_date: datetime.date | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    claim_count: int | Unset = UNSET
    """ Số lần bảo hành """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    is_in_warranty: bool | Unset = UNSET
    """ Còn hạn bảo hành không """
    is_manual: bool | Unset = UNSET
    """ Nhập tay """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        warranty_code: None | str | Unset
        if isinstance(self.warranty_code, Unset):
            warranty_code = UNSET
        else:
            warranty_code = self.warranty_code

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        serial_number: None | str | Unset
        if isinstance(self.serial_number, Unset):
            serial_number = UNSET
        else:
            serial_number = self.serial_number

        customer_id: str | Unset = UNSET
        if not isinstance(self.customer_id, Unset):
            customer_id = str(self.customer_id)

        duration_months = self.duration_months

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        claim_count = self.claim_count

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        is_in_warranty = self.is_in_warranty

        is_manual = self.is_manual

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        customer_phone: None | str | Unset
        if isinstance(self.customer_phone, Unset):
            customer_phone = UNSET
        else:
            customer_phone = self.customer_phone


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if warranty_code is not UNSET:
            field_dict["warrantyCode"] = warranty_code
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if serial_number is not UNSET:
            field_dict["serialNumber"] = serial_number
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if duration_months is not UNSET:
            field_dict["durationMonths"] = duration_months
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if status is not UNSET:
            field_dict["status"] = status
        if claim_count is not UNSET:
            field_dict["claimCount"] = claim_count
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if notes is not UNSET:
            field_dict["notes"] = notes
        if is_in_warranty is not UNSET:
            field_dict["isInWarranty"] = is_in_warranty
        if is_manual is not UNSET:
            field_dict["isManual"] = is_manual
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone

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




        def _parse_warranty_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warranty_code = _parse_warranty_code(d.pop("warrantyCode", UNSET))


        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_serial_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial_number = _parse_serial_number(d.pop("serialNumber", UNSET))


        _customer_id = d.pop("customerId", UNSET)
        customer_id: UUID | Unset
        if isinstance(_customer_id,  Unset):
            customer_id = UNSET
        else:
            customer_id = UUID(_customer_id)




        duration_months = d.pop("durationMonths", UNSET)

        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        claim_count = d.pop("claimCount", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        is_in_warranty = d.pop("isInWarranty", UNSET)

        is_manual = d.pop("isManual", UNSET)

        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        def _parse_customer_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_phone = _parse_customer_phone(d.pop("customerPhone", UNSET))


        warranty_list_dto = cls(
            id=id,
            warranty_code=warranty_code,
            product_id=product_id,
            serial_number=serial_number,
            customer_id=customer_id,
            duration_months=duration_months,
            start_date=start_date,
            end_date=end_date,
            status=status,
            claim_count=claim_count,
            created_at=created_at,
            notes=notes,
            is_in_warranty=is_in_warranty,
            is_manual=is_manual,
            product_name=product_name,
            customer_name=customer_name,
            customer_phone=customer_phone,
        )

        return warranty_list_dto

