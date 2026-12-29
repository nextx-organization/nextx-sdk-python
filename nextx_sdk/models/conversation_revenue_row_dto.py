from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ConversationRevenueRowDto")



@_attrs_define
class ConversationRevenueRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    conversations: int | Unset = UNSET
    """ Các hội thoại """
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    paying_contacts: int | Unset = UNSET
    new_paying_contacts: int | Unset = UNSET
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    conversion_rate: float | Unset = UNSET
    """ Tỷ lệ chuyển đổi, % """
    share: float | Unset = UNSET
    """ Tỷ trọng, % """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        conversations = self.conversations

        contacts = self.contacts

        paying_contacts = self.paying_contacts

        new_paying_contacts = self.new_paying_contacts

        amount = self.amount

        conversion_rate = self.conversion_rate

        share = self.share


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if paying_contacts is not UNSET:
            field_dict["payingContacts"] = paying_contacts
        if new_paying_contacts is not UNSET:
            field_dict["newPayingContacts"] = new_paying_contacts
        if amount is not UNSET:
            field_dict["amount"] = amount
        if conversion_rate is not UNSET:
            field_dict["conversionRate"] = conversion_rate
        if share is not UNSET:
            field_dict["share"] = share

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        conversations = d.pop("conversations", UNSET)

        contacts = d.pop("contacts", UNSET)

        paying_contacts = d.pop("payingContacts", UNSET)

        new_paying_contacts = d.pop("newPayingContacts", UNSET)

        amount = d.pop("amount", UNSET)

        conversion_rate = d.pop("conversionRate", UNSET)

        share = d.pop("share", UNSET)

        conversation_revenue_row_dto = cls(
            key=key,
            label=label,
            conversations=conversations,
            contacts=contacts,
            paying_contacts=paying_contacts,
            new_paying_contacts=new_paying_contacts,
            amount=amount,
            conversion_rate=conversion_rate,
            share=share,
        )

        return conversation_revenue_row_dto

