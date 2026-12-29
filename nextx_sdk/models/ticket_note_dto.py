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






T = TypeVar("T", bound="TicketNoteDto")



@_attrs_define
class TicketNoteDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    ticket_id: UUID | Unset = UNSET
    """ Id phiếu hỗ trợ """
    content: None | str | Unset = UNSET
    """ Nội dung """
    author_id: UUID | Unset = UNSET
    """ Id người viết """
    author_name: None | str | Unset = UNSET
    """ Tên người viết """
    is_internal: bool | Unset = UNSET
    """ Nội bộ, khách không thấy """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    email_requested_at: datetime.datetime | None | Unset = UNSET
    """ Yêu cầu gửi email lúc """
    email_skip_reason: None | str | Unset = UNSET
    """ Lý do không gửi email """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        ticket_id: str | Unset = UNSET
        if not isinstance(self.ticket_id, Unset):
            ticket_id = str(self.ticket_id)

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        author_id: str | Unset = UNSET
        if not isinstance(self.author_id, Unset):
            author_id = str(self.author_id)

        author_name: None | str | Unset
        if isinstance(self.author_name, Unset):
            author_name = UNSET
        else:
            author_name = self.author_name

        is_internal = self.is_internal

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        email_requested_at: None | str | Unset
        if isinstance(self.email_requested_at, Unset):
            email_requested_at = UNSET
        elif isinstance(self.email_requested_at, datetime.datetime):
            email_requested_at = self.email_requested_at.isoformat()
        else:
            email_requested_at = self.email_requested_at

        email_skip_reason: None | str | Unset
        if isinstance(self.email_skip_reason, Unset):
            email_skip_reason = UNSET
        else:
            email_skip_reason = self.email_skip_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if ticket_id is not UNSET:
            field_dict["ticketId"] = ticket_id
        if content is not UNSET:
            field_dict["content"] = content
        if author_id is not UNSET:
            field_dict["authorId"] = author_id
        if author_name is not UNSET:
            field_dict["authorName"] = author_name
        if is_internal is not UNSET:
            field_dict["isInternal"] = is_internal
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if email_requested_at is not UNSET:
            field_dict["emailRequestedAt"] = email_requested_at
        if email_skip_reason is not UNSET:
            field_dict["emailSkipReason"] = email_skip_reason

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




        _ticket_id = d.pop("ticketId", UNSET)
        ticket_id: UUID | Unset
        if isinstance(_ticket_id,  Unset):
            ticket_id = UNSET
        else:
            ticket_id = UUID(_ticket_id)




        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        _author_id = d.pop("authorId", UNSET)
        author_id: UUID | Unset
        if isinstance(_author_id,  Unset):
            author_id = UNSET
        else:
            author_id = UUID(_author_id)




        def _parse_author_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        author_name = _parse_author_name(d.pop("authorName", UNSET))


        is_internal = d.pop("isInternal", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_email_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                email_requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return email_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        email_requested_at = _parse_email_requested_at(d.pop("emailRequestedAt", UNSET))


        def _parse_email_skip_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_skip_reason = _parse_email_skip_reason(d.pop("emailSkipReason", UNSET))


        ticket_note_dto = cls(
            id=id,
            ticket_id=ticket_id,
            content=content,
            author_id=author_id,
            author_name=author_name,
            is_internal=is_internal,
            created_at=created_at,
            email_requested_at=email_requested_at,
            email_skip_reason=email_skip_reason,
        )

        return ticket_note_dto

