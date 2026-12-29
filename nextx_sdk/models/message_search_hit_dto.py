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






T = TypeVar("T", bound="MessageSearchHitDto")



@_attrs_define
class MessageSearchHitDto:
    

    message_id: UUID | Unset = UNSET
    """ Id tin nhắn """
    conversation_id: UUID | Unset = UNSET
    """ Id hội thoại """
    content: None | str | Unset = UNSET
    """ Nội dung """
    sender_type: None | str | Unset = UNSET
    """ Loại người gửi """
    sent_at: datetime.datetime | Unset = UNSET
    """ Thời điểm gửi """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    channel_type: None | str | Unset = UNSET
    """ Loại kênh """
    channel_account_name: None | str | Unset = UNSET
    """ Tên tài khoản kênh """





    def to_dict(self) -> dict[str, Any]:
        message_id: str | Unset = UNSET
        if not isinstance(self.message_id, Unset):
            message_id = str(self.message_id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        sender_type: None | str | Unset
        if isinstance(self.sender_type, Unset):
            sender_type = UNSET
        else:
            sender_type = self.sender_type

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        channel_type: None | str | Unset
        if isinstance(self.channel_type, Unset):
            channel_type = UNSET
        else:
            channel_type = self.channel_type

        channel_account_name: None | str | Unset
        if isinstance(self.channel_account_name, Unset):
            channel_account_name = UNSET
        else:
            channel_account_name = self.channel_account_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if content is not UNSET:
            field_dict["content"] = content
        if sender_type is not UNSET:
            field_dict["senderType"] = sender_type
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if channel_account_name is not UNSET:
            field_dict["channelAccountName"] = channel_account_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _message_id = d.pop("messageId", UNSET)
        message_id: UUID | Unset
        if isinstance(_message_id,  Unset):
            message_id = UNSET
        else:
            message_id = UUID(_message_id)




        _conversation_id = d.pop("conversationId", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id,  Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)




        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        def _parse_sender_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_type = _parse_sender_type(d.pop("senderType", UNSET))


        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at,  Unset):
            sent_at = UNSET
        else:
            sent_at = datetime.datetime.fromisoformat(_sent_at)




        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_channel_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_type = _parse_channel_type(d.pop("channelType", UNSET))


        def _parse_channel_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_account_name = _parse_channel_account_name(d.pop("channelAccountName", UNSET))


        message_search_hit_dto = cls(
            message_id=message_id,
            conversation_id=conversation_id,
            content=content,
            sender_type=sender_type,
            sent_at=sent_at,
            contact_name=contact_name,
            channel_type=channel_type,
            channel_account_name=channel_account_name,
        )

        return message_search_hit_dto

