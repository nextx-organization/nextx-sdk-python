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






T = TypeVar("T", bound="DebtOffsetDto")



@_attrs_define
class DebtOffsetDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    crm_contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    partner_name: None | str | Unset = UNSET
    """ Tên đối tác vừa là khách vừa là nhà cung cấp """
    customer_id: UUID | Unset = UNSET
    """ Id khách hàng trong Bán hàng """
    customer_code: None | str | Unset = UNSET
    """ Mã khách hàng """
    supplier_id: UUID | Unset = UNSET
    """ Id nhà cung cấp """
    supplier_code: None | str | Unset = UNSET
    """ Mã nhà cung cấp """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    receivable_before: float | Unset = UNSET
    """ Khách còn nợ trước khi cấn trừ, VND """
    payable_before: float | Unset = UNSET
    """ Còn nợ nhà cung cấp trước khi cấn trừ, VND """
    offset_date: datetime.datetime | Unset = UNSET
    """ Ngày cấn trừ """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    void_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        crm_contact_id: str | Unset = UNSET
        if not isinstance(self.crm_contact_id, Unset):
            crm_contact_id = str(self.crm_contact_id)

        partner_name: None | str | Unset
        if isinstance(self.partner_name, Unset):
            partner_name = UNSET
        else:
            partner_name = self.partner_name

        customer_id: str | Unset = UNSET
        if not isinstance(self.customer_id, Unset):
            customer_id = str(self.customer_id)

        customer_code: None | str | Unset
        if isinstance(self.customer_code, Unset):
            customer_code = UNSET
        else:
            customer_code = self.customer_code

        supplier_id: str | Unset = UNSET
        if not isinstance(self.supplier_id, Unset):
            supplier_id = str(self.supplier_id)

        supplier_code: None | str | Unset
        if isinstance(self.supplier_code, Unset):
            supplier_code = UNSET
        else:
            supplier_code = self.supplier_code

        amount = self.amount

        receivable_before = self.receivable_before

        payable_before = self.payable_before

        offset_date: str | Unset = UNSET
        if not isinstance(self.offset_date, Unset):
            offset_date = self.offset_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        void_reason: None | str | Unset
        if isinstance(self.void_reason, Unset):
            void_reason = UNSET
        else:
            void_reason = self.void_reason

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if partner_name is not UNSET:
            field_dict["partnerName"] = partner_name
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if customer_code is not UNSET:
            field_dict["customerCode"] = customer_code
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if supplier_code is not UNSET:
            field_dict["supplierCode"] = supplier_code
        if amount is not UNSET:
            field_dict["amount"] = amount
        if receivable_before is not UNSET:
            field_dict["receivableBefore"] = receivable_before
        if payable_before is not UNSET:
            field_dict["payableBefore"] = payable_before
        if offset_date is not UNSET:
            field_dict["offsetDate"] = offset_date
        if status is not UNSET:
            field_dict["status"] = status
        if notes is not UNSET:
            field_dict["notes"] = notes
        if void_reason is not UNSET:
            field_dict["voidReason"] = void_reason
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        _crm_contact_id = d.pop("crmContactId", UNSET)
        crm_contact_id: UUID | Unset
        if isinstance(_crm_contact_id,  Unset):
            crm_contact_id = UNSET
        else:
            crm_contact_id = UUID(_crm_contact_id)




        def _parse_partner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_name = _parse_partner_name(d.pop("partnerName", UNSET))


        _customer_id = d.pop("customerId", UNSET)
        customer_id: UUID | Unset
        if isinstance(_customer_id,  Unset):
            customer_id = UNSET
        else:
            customer_id = UUID(_customer_id)




        def _parse_customer_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_code = _parse_customer_code(d.pop("customerCode", UNSET))


        _supplier_id = d.pop("supplierId", UNSET)
        supplier_id: UUID | Unset
        if isinstance(_supplier_id,  Unset):
            supplier_id = UNSET
        else:
            supplier_id = UUID(_supplier_id)




        def _parse_supplier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_code = _parse_supplier_code(d.pop("supplierCode", UNSET))


        amount = d.pop("amount", UNSET)

        receivable_before = d.pop("receivableBefore", UNSET)

        payable_before = d.pop("payableBefore", UNSET)

        _offset_date = d.pop("offsetDate", UNSET)
        offset_date: datetime.datetime | Unset
        if isinstance(_offset_date,  Unset):
            offset_date = UNSET
        else:
            offset_date = datetime.datetime.fromisoformat(_offset_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_void_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        void_reason = _parse_void_reason(d.pop("voidReason", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        debt_offset_dto = cls(
            id=id,
            code=code,
            crm_contact_id=crm_contact_id,
            partner_name=partner_name,
            customer_id=customer_id,
            customer_code=customer_code,
            supplier_id=supplier_id,
            supplier_code=supplier_code,
            amount=amount,
            receivable_before=receivable_before,
            payable_before=payable_before,
            offset_date=offset_date,
            status=status,
            notes=notes,
            void_reason=void_reason,
            created_at=created_at,
        )

        return debt_offset_dto

