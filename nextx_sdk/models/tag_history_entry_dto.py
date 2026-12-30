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






T = TypeVar("T", bound="TagHistoryEntryDto")



@_attrs_define
class TagHistoryEntryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    conversation_id: UUID | Unset = UNSET
    """ Id hội thoại """
    tag_id: UUID | Unset = UNSET
    """ Id nhãn """
    tag_name: None | str | Unset = UNSET
    """ Tên nhãn """
    tag_color: None | str | Unset = UNSET
    """ Màu nhãn """
    action: None | str | Unset = UNSET
    """ Việc gắn hay gỡ nhãn: `Assigned`, `Removed` """
    is_auto: bool | Unset = UNSET
    """ `true` khi hệ thống tự gắn nhãn theo luật """
    performed_by: None | Unset | UUID = UNSET
    """ Id người gắn hoặc gỡ nhãn, `null` khi hệ thống tự làm """
    performed_by_name: None | str | Unset = UNSET
    """ Tên người gắn hoặc gỡ nhãn """
    performed_at: datetime.datetime | Unset = UNSET
    """ Thời điểm gắn hoặc gỡ nhãn """
    channel_contact_id: None | Unset | UUID = UNSET
    """ Id khách trên kênh """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    anchor_message_id: None | Unset | UUID = UNSET
    """ Id tin nhắn khiến nhãn được gắn """
    auto_rule_id: None | Unset | UUID = UNSET
    """ Id luật tự gắn nhãn, `null` khi gắn tay """
    auto_rule_keyword: None | str | Unset = UNSET
    """ Từ khoá khớp với luật """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        tag_id: str | Unset = UNSET
        if not isinstance(self.tag_id, Unset):
            tag_id = str(self.tag_id)

        tag_name: None | str | Unset
        if isinstance(self.tag_name, Unset):
            tag_name = UNSET
        else:
            tag_name = self.tag_name

        tag_color: None | str | Unset
        if isinstance(self.tag_color, Unset):
            tag_color = UNSET
        else:
            tag_color = self.tag_color

        action: None | str | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        else:
            action = self.action

        is_auto = self.is_auto

        performed_by: None | str | Unset
        if isinstance(self.performed_by, Unset):
            performed_by = UNSET
        elif isinstance(self.performed_by, UUID):
            performed_by = str(self.performed_by)
        else:
            performed_by = self.performed_by

        performed_by_name: None | str | Unset
        if isinstance(self.performed_by_name, Unset):
            performed_by_name = UNSET
        else:
            performed_by_name = self.performed_by_name

        performed_at: str | Unset = UNSET
        if not isinstance(self.performed_at, Unset):
            performed_at = self.performed_at.isoformat()

        channel_contact_id: None | str | Unset
        if isinstance(self.channel_contact_id, Unset):
            channel_contact_id = UNSET
        elif isinstance(self.channel_contact_id, UUID):
            channel_contact_id = str(self.channel_contact_id)
        else:
            channel_contact_id = self.channel_contact_id

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        anchor_message_id: None | str | Unset
        if isinstance(self.anchor_message_id, Unset):
            anchor_message_id = UNSET
        elif isinstance(self.anchor_message_id, UUID):
            anchor_message_id = str(self.anchor_message_id)
        else:
            anchor_message_id = self.anchor_message_id

        auto_rule_id: None | str | Unset
        if isinstance(self.auto_rule_id, Unset):
            auto_rule_id = UNSET
        elif isinstance(self.auto_rule_id, UUID):
            auto_rule_id = str(self.auto_rule_id)
        else:
            auto_rule_id = self.auto_rule_id

        auto_rule_keyword: None | str | Unset
        if isinstance(self.auto_rule_keyword, Unset):
            auto_rule_keyword = UNSET
        else:
            auto_rule_keyword = self.auto_rule_keyword


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if tag_id is not UNSET:
            field_dict["tagId"] = tag_id
        if tag_name is not UNSET:
            field_dict["tagName"] = tag_name
        if tag_color is not UNSET:
            field_dict["tagColor"] = tag_color
        if action is not UNSET:
            field_dict["action"] = action
        if is_auto is not UNSET:
            field_dict["isAuto"] = is_auto
        if performed_by is not UNSET:
            field_dict["performedBy"] = performed_by
        if performed_by_name is not UNSET:
            field_dict["performedByName"] = performed_by_name
        if performed_at is not UNSET:
            field_dict["performedAt"] = performed_at
        if channel_contact_id is not UNSET:
            field_dict["channelContactId"] = channel_contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if anchor_message_id is not UNSET:
            field_dict["anchorMessageId"] = anchor_message_id
        if auto_rule_id is not UNSET:
            field_dict["autoRuleId"] = auto_rule_id
        if auto_rule_keyword is not UNSET:
            field_dict["autoRuleKeyword"] = auto_rule_keyword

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




        _conversation_id = d.pop("conversationId", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id,  Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)




        _tag_id = d.pop("tagId", UNSET)
        tag_id: UUID | Unset
        if isinstance(_tag_id,  Unset):
            tag_id = UNSET
        else:
            tag_id = UUID(_tag_id)




        def _parse_tag_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_name = _parse_tag_name(d.pop("tagName", UNSET))


        def _parse_tag_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_color = _parse_tag_color(d.pop("tagColor", UNSET))


        def _parse_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        action = _parse_action(d.pop("action", UNSET))


        is_auto = d.pop("isAuto", UNSET)

        def _parse_performed_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                performed_by_type_0 = UUID(data)



                return performed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        performed_by = _parse_performed_by(d.pop("performedBy", UNSET))


        def _parse_performed_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        performed_by_name = _parse_performed_by_name(d.pop("performedByName", UNSET))


        _performed_at = d.pop("performedAt", UNSET)
        performed_at: datetime.datetime | Unset
        if isinstance(_performed_at,  Unset):
            performed_at = UNSET
        else:
            performed_at = datetime.datetime.fromisoformat(_performed_at)




        def _parse_channel_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_contact_id_type_0 = UUID(data)



                return channel_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        channel_contact_id = _parse_channel_contact_id(d.pop("channelContactId", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_anchor_message_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                anchor_message_id_type_0 = UUID(data)



                return anchor_message_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        anchor_message_id = _parse_anchor_message_id(d.pop("anchorMessageId", UNSET))


        def _parse_auto_rule_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auto_rule_id_type_0 = UUID(data)



                return auto_rule_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        auto_rule_id = _parse_auto_rule_id(d.pop("autoRuleId", UNSET))


        def _parse_auto_rule_keyword(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auto_rule_keyword = _parse_auto_rule_keyword(d.pop("autoRuleKeyword", UNSET))


        tag_history_entry_dto = cls(
            id=id,
            conversation_id=conversation_id,
            tag_id=tag_id,
            tag_name=tag_name,
            tag_color=tag_color,
            action=action,
            is_auto=is_auto,
            performed_by=performed_by,
            performed_by_name=performed_by_name,
            performed_at=performed_at,
            channel_contact_id=channel_contact_id,
            contact_name=contact_name,
            anchor_message_id=anchor_message_id,
            auto_rule_id=auto_rule_id,
            auto_rule_keyword=auto_rule_keyword,
        )

        return tag_history_entry_dto

