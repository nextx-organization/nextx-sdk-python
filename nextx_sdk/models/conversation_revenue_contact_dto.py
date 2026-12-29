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






T = TypeVar("T", bound="ConversationRevenueContactDto")



@_attrs_define
class ConversationRevenueContactDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_code: None | str | Unset = UNSET
    """ Mã khách """
    first_conversation_id: UUID | Unset = UNSET
    first_conversation_at: datetime.datetime | Unset = UNSET
    key: None | str | Unset = UNSET
    """ Mã """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    first_paid_on: datetime.date | None | Unset = UNSET
    new_customer: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        contact_code: None | str | Unset
        if isinstance(self.contact_code, Unset):
            contact_code = UNSET
        else:
            contact_code = self.contact_code

        first_conversation_id: str | Unset = UNSET
        if not isinstance(self.first_conversation_id, Unset):
            first_conversation_id = str(self.first_conversation_id)

        first_conversation_at: str | Unset = UNSET
        if not isinstance(self.first_conversation_at, Unset):
            first_conversation_at = self.first_conversation_at.isoformat()

        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        amount = self.amount

        first_paid_on: None | str | Unset
        if isinstance(self.first_paid_on, Unset):
            first_paid_on = UNSET
        elif isinstance(self.first_paid_on, datetime.date):
            first_paid_on = self.first_paid_on.isoformat()
        else:
            first_paid_on = self.first_paid_on

        new_customer = self.new_customer


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_code is not UNSET:
            field_dict["contactCode"] = contact_code
        if first_conversation_id is not UNSET:
            field_dict["firstConversationId"] = first_conversation_id
        if first_conversation_at is not UNSET:
            field_dict["firstConversationAt"] = first_conversation_at
        if key is not UNSET:
            field_dict["key"] = key
        if amount is not UNSET:
            field_dict["amount"] = amount
        if first_paid_on is not UNSET:
            field_dict["firstPaidOn"] = first_paid_on
        if new_customer is not UNSET:
            field_dict["newCustomer"] = new_customer

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_contact_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_code = _parse_contact_code(d.pop("contactCode", UNSET))


        _first_conversation_id = d.pop("firstConversationId", UNSET)
        first_conversation_id: UUID | Unset
        if isinstance(_first_conversation_id,  Unset):
            first_conversation_id = UNSET
        else:
            first_conversation_id = UUID(_first_conversation_id)




        _first_conversation_at = d.pop("firstConversationAt", UNSET)
        first_conversation_at: datetime.datetime | Unset
        if isinstance(_first_conversation_at,  Unset):
            first_conversation_at = UNSET
        else:
            first_conversation_at = datetime.datetime.fromisoformat(_first_conversation_at)




        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        amount = d.pop("amount", UNSET)

        def _parse_first_paid_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_paid_on_type_0 = datetime.date.fromisoformat(data)



                return first_paid_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        first_paid_on = _parse_first_paid_on(d.pop("firstPaidOn", UNSET))


        new_customer = d.pop("newCustomer", UNSET)

        conversation_revenue_contact_dto = cls(
            contact_id=contact_id,
            contact_name=contact_name,
            contact_code=contact_code,
            first_conversation_id=first_conversation_id,
            first_conversation_at=first_conversation_at,
            key=key,
            amount=amount,
            first_paid_on=first_paid_on,
            new_customer=new_customer,
        )

        return conversation_revenue_contact_dto

