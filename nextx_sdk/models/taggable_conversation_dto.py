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

if TYPE_CHECKING:
  from ..models.tag_brief_dto import TagBriefDto





T = TypeVar("T", bound="TaggableConversationDto")



@_attrs_define
class TaggableConversationDto:
    

    conversation_id: UUID | Unset = UNSET
    """ Id hội thoại """
    channel_contact_id: UUID | Unset = UNSET
    """ Id khách trên kênh """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    channel_type: None | str | Unset = UNSET
    """ Loại kênh """
    last_message_at: datetime.datetime | None | Unset = UNSET
    """ Tin nhắn gần nhất lúc """
    tags: list[TagBriefDto] | None | Unset = UNSET
    """ Các nhãn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.tag_brief_dto import TagBriefDto # noqa: PLC0415
        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        channel_contact_id: str | Unset = UNSET
        if not isinstance(self.channel_contact_id, Unset):
            channel_contact_id = str(self.channel_contact_id)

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

        last_message_at: None | str | Unset
        if isinstance(self.last_message_at, Unset):
            last_message_at = UNSET
        elif isinstance(self.last_message_at, datetime.datetime):
            last_message_at = self.last_message_at.isoformat()
        else:
            last_message_at = self.last_message_at

        tags: list[dict[str, Any]] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.to_dict()
                tags.append(tags_type_0_item)


        else:
            tags = self.tags


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if channel_contact_id is not UNSET:
            field_dict["channelContactId"] = channel_contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if last_message_at is not UNSET:
            field_dict["lastMessageAt"] = last_message_at
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tag_brief_dto import TagBriefDto # noqa: PLC0415
        d = dict(src_dict)
        _conversation_id = d.pop("conversationId", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id,  Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)




        _channel_contact_id = d.pop("channelContactId", UNSET)
        channel_contact_id: UUID | Unset
        if isinstance(_channel_contact_id,  Unset):
            channel_contact_id = UNSET
        else:
            channel_contact_id = UUID(_channel_contact_id)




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


        def _parse_last_message_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_message_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_message_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_message_at = _parse_last_message_at(d.pop("lastMessageAt", UNSET))


        def _parse_tags(data: object) -> list[TagBriefDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in (_tags_type_0):
                    tags_type_0_item = TagBriefDto.from_dict(tags_type_0_item_data)



                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TagBriefDto] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        taggable_conversation_dto = cls(
            conversation_id=conversation_id,
            channel_contact_id=channel_contact_id,
            contact_name=contact_name,
            channel_type=channel_type,
            last_message_at=last_message_at,
            tags=tags,
        )

        return taggable_conversation_dto

