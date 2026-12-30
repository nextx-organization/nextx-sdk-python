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






T = TypeVar("T", bound="FeedbackQueueItemDto")



@_attrs_define
class FeedbackQueueItemDto:
    

    id: UUID
    """ Id bản ghi """
    status: None | str
    """ Trạng thái """
    member_name: None | str
    """ Tên hội viên """
    preview: None | str
    """ Đoạn đầu của tin gần nhất """
    last_message_at: datetime.datetime
    """ Tin nhắn gần nhất lúc """
    reopen_count: int
    """ Số lần mở lại """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: None | str
        status = self.status

        member_name: None | str
        member_name = self.member_name

        preview: None | str
        preview = self.preview

        last_message_at = self.last_message_at.isoformat()

        reopen_count = self.reopen_count

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "status": status,
            "memberName": member_name,
            "preview": preview,
            "lastMessageAt": last_message_at,
            "reopenCount": reopen_count,
        })
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_member_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_name = _parse_member_name(d.pop("memberName"))


        def _parse_preview(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        preview = _parse_preview(d.pop("preview"))


        last_message_at = datetime.datetime.fromisoformat(d.pop("lastMessageAt"))




        reopen_count = d.pop("reopenCount")

        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_assignee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_id_type_0 = UUID(data)



                return assignee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_id = _parse_assignee_id(d.pop("assigneeId", UNSET))


        feedback_queue_item_dto = cls(
            id=id,
            status=status,
            member_name=member_name,
            preview=preview,
            last_message_at=last_message_at,
            reopen_count=reopen_count,
            branch_name=branch_name,
            assignee_id=assignee_id,
        )

        return feedback_queue_item_dto

