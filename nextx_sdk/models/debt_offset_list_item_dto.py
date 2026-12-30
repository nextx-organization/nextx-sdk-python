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






T = TypeVar("T", bound="DebtOffsetListItemDto")



@_attrs_define
class DebtOffsetListItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    crm_contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    partner_name: None | str | Unset = UNSET
    """ Tên đối tác vừa là khách vừa là nhà cung cấp """
    customer_code: None | str | Unset = UNSET
    """ Mã khách hàng """
    supplier_code: None | str | Unset = UNSET
    """ Mã nhà cung cấp """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    offset_date: datetime.datetime | Unset = UNSET
    """ Ngày cấn trừ """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    notes: None | str | Unset = UNSET
    """ Ghi chú """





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

        customer_code: None | str | Unset
        if isinstance(self.customer_code, Unset):
            customer_code = UNSET
        else:
            customer_code = self.customer_code

        supplier_code: None | str | Unset
        if isinstance(self.supplier_code, Unset):
            supplier_code = UNSET
        else:
            supplier_code = self.supplier_code

        amount = self.amount

        offset_date: str | Unset = UNSET
        if not isinstance(self.offset_date, Unset):
            offset_date = self.offset_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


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
        if customer_code is not UNSET:
            field_dict["customerCode"] = customer_code
        if supplier_code is not UNSET:
            field_dict["supplierCode"] = supplier_code
        if amount is not UNSET:
            field_dict["amount"] = amount
        if offset_date is not UNSET:
            field_dict["offsetDate"] = offset_date
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if notes is not UNSET:
            field_dict["notes"] = notes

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


        def _parse_customer_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_code = _parse_customer_code(d.pop("customerCode", UNSET))


        def _parse_supplier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_code = _parse_supplier_code(d.pop("supplierCode", UNSET))


        amount = d.pop("amount", UNSET)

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


        debt_offset_list_item_dto = cls(
            id=id,
            code=code,
            crm_contact_id=crm_contact_id,
            partner_name=partner_name,
            customer_code=customer_code,
            supplier_code=supplier_code,
            amount=amount,
            offset_date=offset_date,
            status=status,
            created_at=created_at,
            notes=notes,
        )

        return debt_offset_list_item_dto

