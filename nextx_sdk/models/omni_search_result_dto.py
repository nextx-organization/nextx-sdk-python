from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.crm_contact_search_hit_dto import CrmContactSearchHitDto
  from ..models.message_search_hit_dto import MessageSearchHitDto





T = TypeVar("T", bound="OmniSearchResultDto")



@_attrs_define
class OmniSearchResultDto:
    

    conversations: list[MessageSearchHitDto] | None | Unset = UNSET
    """ Các hội thoại """
    contacts: list[CrmContactSearchHitDto] | None | Unset = UNSET
    """ Các khách hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.crm_contact_search_hit_dto import CrmContactSearchHitDto # noqa: PLC0415
        from ..models.message_search_hit_dto import MessageSearchHitDto # noqa: PLC0415
        conversations: list[dict[str, Any]] | None | Unset
        if isinstance(self.conversations, Unset):
            conversations = UNSET
        elif isinstance(self.conversations, list):
            conversations = []
            for conversations_type_0_item_data in self.conversations:
                conversations_type_0_item = conversations_type_0_item_data.to_dict()
                conversations.append(conversations_type_0_item)


        else:
            conversations = self.conversations

        contacts: list[dict[str, Any]] | None | Unset
        if isinstance(self.contacts, Unset):
            contacts = UNSET
        elif isinstance(self.contacts, list):
            contacts = []
            for contacts_type_0_item_data in self.contacts:
                contacts_type_0_item = contacts_type_0_item_data.to_dict()
                contacts.append(contacts_type_0_item)


        else:
            contacts = self.contacts


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if contacts is not UNSET:
            field_dict["contacts"] = contacts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.crm_contact_search_hit_dto import CrmContactSearchHitDto # noqa: PLC0415
        from ..models.message_search_hit_dto import MessageSearchHitDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_conversations(data: object) -> list[MessageSearchHitDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                conversations_type_0 = []
                _conversations_type_0 = data
                for conversations_type_0_item_data in (_conversations_type_0):
                    conversations_type_0_item = MessageSearchHitDto.from_dict(conversations_type_0_item_data)



                    conversations_type_0.append(conversations_type_0_item)

                return conversations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MessageSearchHitDto] | None | Unset, data)

        conversations = _parse_conversations(d.pop("conversations", UNSET))


        def _parse_contacts(data: object) -> list[CrmContactSearchHitDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contacts_type_0 = []
                _contacts_type_0 = data
                for contacts_type_0_item_data in (_contacts_type_0):
                    contacts_type_0_item = CrmContactSearchHitDto.from_dict(contacts_type_0_item_data)



                    contacts_type_0.append(contacts_type_0_item)

                return contacts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CrmContactSearchHitDto] | None | Unset, data)

        contacts = _parse_contacts(d.pop("contacts", UNSET))


        omni_search_result_dto = cls(
            conversations=conversations,
            contacts=contacts,
        )

        return omni_search_result_dto

