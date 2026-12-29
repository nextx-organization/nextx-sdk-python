from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ChannelAccountReportDto")



@_attrs_define
class ChannelAccountReportDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    display_name: None | str | Unset = UNSET
    """ Tên hiển thị """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    conversations: int | Unset = UNSET
    """ Các hội thoại """
    messages: int | Unset = UNSET
    returning: int | Unset = UNSET
    new_phones: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        conversations = self.conversations

        messages = self.messages

        returning = self.returning

        new_phones = self.new_phones


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if status is not UNSET:
            field_dict["status"] = status
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if messages is not UNSET:
            field_dict["messages"] = messages
        if returning is not UNSET:
            field_dict["returning"] = returning
        if new_phones is not UNSET:
            field_dict["newPhones"] = new_phones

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




        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        conversations = d.pop("conversations", UNSET)

        messages = d.pop("messages", UNSET)

        returning = d.pop("returning", UNSET)

        new_phones = d.pop("newPhones", UNSET)

        channel_account_report_dto = cls(
            id=id,
            display_name=display_name,
            status=status,
            conversations=conversations,
            messages=messages,
            returning=returning,
            new_phones=new_phones,
        )

        return channel_account_report_dto

