from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="NotificationConfig")



@_attrs_define
class NotificationConfig:
    

    new_conversation: bool | Unset = UNSET
    """ Báo khi có hội thoại mới """
    agent_assigned: bool | Unset = UNSET
    """ Báo khi được giao hội thoại """
    new_message: bool | Unset = UNSET
    """ Báo khi có tin nhắn mới """
    conversation_resolved: bool | Unset = UNSET
    """ Báo khi hội thoại đã xong """
    bot_escalated: bool | Unset = UNSET
    """ Báo khi bot chuyển cho người """
    channel_disconnected: bool | Unset = UNSET
    """ Báo khi kênh chat mất kết nối """





    def to_dict(self) -> dict[str, Any]:
        new_conversation = self.new_conversation

        agent_assigned = self.agent_assigned

        new_message = self.new_message

        conversation_resolved = self.conversation_resolved

        bot_escalated = self.bot_escalated

        channel_disconnected = self.channel_disconnected


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if new_conversation is not UNSET:
            field_dict["newConversation"] = new_conversation
        if agent_assigned is not UNSET:
            field_dict["agentAssigned"] = agent_assigned
        if new_message is not UNSET:
            field_dict["newMessage"] = new_message
        if conversation_resolved is not UNSET:
            field_dict["conversationResolved"] = conversation_resolved
        if bot_escalated is not UNSET:
            field_dict["botEscalated"] = bot_escalated
        if channel_disconnected is not UNSET:
            field_dict["channelDisconnected"] = channel_disconnected

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_conversation = d.pop("newConversation", UNSET)

        agent_assigned = d.pop("agentAssigned", UNSET)

        new_message = d.pop("newMessage", UNSET)

        conversation_resolved = d.pop("conversationResolved", UNSET)

        bot_escalated = d.pop("botEscalated", UNSET)

        channel_disconnected = d.pop("channelDisconnected", UNSET)

        notification_config = cls(
            new_conversation=new_conversation,
            agent_assigned=agent_assigned,
            new_message=new_message,
            conversation_resolved=conversation_resolved,
            bot_escalated=bot_escalated,
            channel_disconnected=channel_disconnected,
        )

        return notification_config

