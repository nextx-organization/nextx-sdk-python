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






T = TypeVar("T", bound="CommentClusterDto")



@_attrs_define
class CommentClusterDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_avatar_url: None | str | Unset = UNSET
    """ Ảnh của khách """
    session_no: int | Unset = UNSET
    """ Số thứ tự cụm bình luận của khách """
    is_handled: bool | Unset = UNSET
    """ Cụm bình luận đã xử lý chưa """
    handled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đánh dấu đã xử lý """
    handled_by: None | Unset | UUID = UNSET
    """ Id người đánh dấu đã xử lý """
    first_comment_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bình luận đầu tiên """
    last_comment_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bình luận gần nhất """
    comment_count: int | Unset = UNSET
    """ Số bình luận """
    dm_conversation_id: None | Unset | UUID = UNSET
    """ Id hội thoại nhắn riêng với khách này """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        contact_avatar_url: None | str | Unset
        if isinstance(self.contact_avatar_url, Unset):
            contact_avatar_url = UNSET
        else:
            contact_avatar_url = self.contact_avatar_url

        session_no = self.session_no

        is_handled = self.is_handled

        handled_at: None | str | Unset
        if isinstance(self.handled_at, Unset):
            handled_at = UNSET
        elif isinstance(self.handled_at, datetime.datetime):
            handled_at = self.handled_at.isoformat()
        else:
            handled_at = self.handled_at

        handled_by: None | str | Unset
        if isinstance(self.handled_by, Unset):
            handled_by = UNSET
        elif isinstance(self.handled_by, UUID):
            handled_by = str(self.handled_by)
        else:
            handled_by = self.handled_by

        first_comment_at: str | Unset = UNSET
        if not isinstance(self.first_comment_at, Unset):
            first_comment_at = self.first_comment_at.isoformat()

        last_comment_at: str | Unset = UNSET
        if not isinstance(self.last_comment_at, Unset):
            last_comment_at = self.last_comment_at.isoformat()

        comment_count = self.comment_count

        dm_conversation_id: None | str | Unset
        if isinstance(self.dm_conversation_id, Unset):
            dm_conversation_id = UNSET
        elif isinstance(self.dm_conversation_id, UUID):
            dm_conversation_id = str(self.dm_conversation_id)
        else:
            dm_conversation_id = self.dm_conversation_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_avatar_url is not UNSET:
            field_dict["contactAvatarUrl"] = contact_avatar_url
        if session_no is not UNSET:
            field_dict["sessionNo"] = session_no
        if is_handled is not UNSET:
            field_dict["isHandled"] = is_handled
        if handled_at is not UNSET:
            field_dict["handledAt"] = handled_at
        if handled_by is not UNSET:
            field_dict["handledBy"] = handled_by
        if first_comment_at is not UNSET:
            field_dict["firstCommentAt"] = first_comment_at
        if last_comment_at is not UNSET:
            field_dict["lastCommentAt"] = last_comment_at
        if comment_count is not UNSET:
            field_dict["commentCount"] = comment_count
        if dm_conversation_id is not UNSET:
            field_dict["dmConversationId"] = dm_conversation_id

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


        def _parse_contact_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_avatar_url = _parse_contact_avatar_url(d.pop("contactAvatarUrl", UNSET))


        session_no = d.pop("sessionNo", UNSET)

        is_handled = d.pop("isHandled", UNSET)

        def _parse_handled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                handled_at_type_0 = datetime.datetime.fromisoformat(data)



                return handled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        handled_at = _parse_handled_at(d.pop("handledAt", UNSET))


        def _parse_handled_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                handled_by_type_0 = UUID(data)



                return handled_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        handled_by = _parse_handled_by(d.pop("handledBy", UNSET))


        _first_comment_at = d.pop("firstCommentAt", UNSET)
        first_comment_at: datetime.datetime | Unset
        if isinstance(_first_comment_at,  Unset):
            first_comment_at = UNSET
        else:
            first_comment_at = datetime.datetime.fromisoformat(_first_comment_at)




        _last_comment_at = d.pop("lastCommentAt", UNSET)
        last_comment_at: datetime.datetime | Unset
        if isinstance(_last_comment_at,  Unset):
            last_comment_at = UNSET
        else:
            last_comment_at = datetime.datetime.fromisoformat(_last_comment_at)




        comment_count = d.pop("commentCount", UNSET)

        def _parse_dm_conversation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                dm_conversation_id_type_0 = UUID(data)



                return dm_conversation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        dm_conversation_id = _parse_dm_conversation_id(d.pop("dmConversationId", UNSET))


        comment_cluster_dto = cls(
            id=id,
            contact_id=contact_id,
            contact_name=contact_name,
            contact_avatar_url=contact_avatar_url,
            session_no=session_no,
            is_handled=is_handled,
            handled_at=handled_at,
            handled_by=handled_by,
            first_comment_at=first_comment_at,
            last_comment_at=last_comment_at,
            comment_count=comment_count,
            dm_conversation_id=dm_conversation_id,
        )

        return comment_cluster_dto

