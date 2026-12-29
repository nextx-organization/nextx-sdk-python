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






T = TypeVar("T", bound="VoucherListItemDto")



@_attrs_define
class VoucherListItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    legal_entity_id: UUID | Unset = UNSET
    """ Id pháp nhân """
    type_: None | str | Unset = UNSET
    """ Loại """
    number: None | str | Unset = UNSET
    """ Số """
    voucher_date: datetime.date | Unset = UNSET
    """ Ngày chứng từ """
    posting_date: datetime.date | Unset = UNSET
    """ Ngày hạch toán """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    description: None | str | Unset = UNSET
    """ Mô tả """
    object_type: None | str | Unset = UNSET
    """ Loại đối tượng công nợ """
    object_id: None | Unset | UUID = UNSET
    """ Id đối tượng công nợ """
    total_debit: float | Unset = UNSET
    """ Tổng bên nợ, VND """
    total_credit: float | Unset = UNSET
    """ Tổng bên có, VND """
    attachment_count: int | Unset = UNSET
    """ Số tệp đính kèm """
    category_id: None | Unset | UUID = UNSET
    """ Id danh mục """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        legal_entity_id: str | Unset = UNSET
        if not isinstance(self.legal_entity_id, Unset):
            legal_entity_id = str(self.legal_entity_id)

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        voucher_date: str | Unset = UNSET
        if not isinstance(self.voucher_date, Unset):
            voucher_date = self.voucher_date.isoformat()

        posting_date: str | Unset = UNSET
        if not isinstance(self.posting_date, Unset):
            posting_date = self.posting_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        object_type: None | str | Unset
        if isinstance(self.object_type, Unset):
            object_type = UNSET
        else:
            object_type = self.object_type

        object_id: None | str | Unset
        if isinstance(self.object_id, Unset):
            object_id = UNSET
        elif isinstance(self.object_id, UUID):
            object_id = str(self.object_id)
        else:
            object_id = self.object_id

        total_debit = self.total_debit

        total_credit = self.total_credit

        attachment_count = self.attachment_count

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        elif isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if legal_entity_id is not UNSET:
            field_dict["legalEntityId"] = legal_entity_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if number is not UNSET:
            field_dict["number"] = number
        if voucher_date is not UNSET:
            field_dict["voucherDate"] = voucher_date
        if posting_date is not UNSET:
            field_dict["postingDate"] = posting_date
        if status is not UNSET:
            field_dict["status"] = status
        if description is not UNSET:
            field_dict["description"] = description
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_id is not UNSET:
            field_dict["objectId"] = object_id
        if total_debit is not UNSET:
            field_dict["totalDebit"] = total_debit
        if total_credit is not UNSET:
            field_dict["totalCredit"] = total_credit
        if attachment_count is not UNSET:
            field_dict["attachmentCount"] = attachment_count
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id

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




        _legal_entity_id = d.pop("legalEntityId", UNSET)
        legal_entity_id: UUID | Unset
        if isinstance(_legal_entity_id,  Unset):
            legal_entity_id = UNSET
        else:
            legal_entity_id = UUID(_legal_entity_id)




        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        _voucher_date = d.pop("voucherDate", UNSET)
        voucher_date: datetime.date | Unset
        if isinstance(_voucher_date,  Unset):
            voucher_date = UNSET
        else:
            voucher_date = datetime.date.fromisoformat(_voucher_date)




        _posting_date = d.pop("postingDate", UNSET)
        posting_date: datetime.date | Unset
        if isinstance(_posting_date,  Unset):
            posting_date = UNSET
        else:
            posting_date = datetime.date.fromisoformat(_posting_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_object_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_type = _parse_object_type(d.pop("objectType", UNSET))


        def _parse_object_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                object_id_type_0 = UUID(data)



                return object_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        object_id = _parse_object_id(d.pop("objectId", UNSET))


        total_debit = d.pop("totalDebit", UNSET)

        total_credit = d.pop("totalCredit", UNSET)

        attachment_count = d.pop("attachmentCount", UNSET)

        def _parse_category_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_id_type_0 = UUID(data)



                return category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        category_id = _parse_category_id(d.pop("categoryId", UNSET))


        voucher_list_item_dto = cls(
            id=id,
            legal_entity_id=legal_entity_id,
            type_=type_,
            number=number,
            voucher_date=voucher_date,
            posting_date=posting_date,
            status=status,
            description=description,
            object_type=object_type,
            object_id=object_id,
            total_debit=total_debit,
            total_credit=total_credit,
            attachment_count=attachment_count,
            category_id=category_id,
        )

        return voucher_list_item_dto

