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






T = TypeVar("T", bound="SurveyGroupReportResponseDto")



@_attrs_define
class SurveyGroupReportResponseDto:
    

    response_id: UUID | Unset = UNSET
    """ Id câu trả lời khảo sát """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    conversation_id: None | Unset | UUID = UNSET
    """ Id hội thoại """
    group_name: None | str | Unset = UNSET
    """ Tên nhóm """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    responder_name: None | str | Unset = UNSET
    """ Tên người trả lời """
    issue: None | str | Unset = UNSET
    """ Vấn đề khách nêu """
    waited: None | str | Unset = UNSET
    """ Khách tự đánh giá thời gian chờ """
    wait_minutes: int | None | Unset = UNSET
    """ Số phút khách chờ """
    resolved: None | str | Unset = UNSET
    """ Khách cho biết đã xử lý xong chưa: `done`, `partial`, `no` """
    callback: None | str | Unset = UNSET
    """ Khách có muốn được gọi lại không """
    callback_note: None | str | Unset = UNSET
    """ Ghi chú gọi lại """
    rating: float | None | Unset = UNSET
    """ Đánh giá """
    comment: None | str | Unset = UNSET
    """ Nhận xét """
    alert_level: None | str | Unset = UNSET
    """ Mức cảnh báo: `ok` ổn, `callback` cần gọi lại, `review` cần xem lại, `urgent` cần xử lý ngay """





    def to_dict(self) -> dict[str, Any]:
        response_id: str | Unset = UNSET
        if not isinstance(self.response_id, Unset):
            response_id = str(self.response_id)

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        conversation_id: None | str | Unset
        if isinstance(self.conversation_id, Unset):
            conversation_id = UNSET
        elif isinstance(self.conversation_id, UUID):
            conversation_id = str(self.conversation_id)
        else:
            conversation_id = self.conversation_id

        group_name: None | str | Unset
        if isinstance(self.group_name, Unset):
            group_name = UNSET
        else:
            group_name = self.group_name

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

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

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        responder_name: None | str | Unset
        if isinstance(self.responder_name, Unset):
            responder_name = UNSET
        else:
            responder_name = self.responder_name

        issue: None | str | Unset
        if isinstance(self.issue, Unset):
            issue = UNSET
        else:
            issue = self.issue

        waited: None | str | Unset
        if isinstance(self.waited, Unset):
            waited = UNSET
        else:
            waited = self.waited

        wait_minutes: int | None | Unset
        if isinstance(self.wait_minutes, Unset):
            wait_minutes = UNSET
        else:
            wait_minutes = self.wait_minutes

        resolved: None | str | Unset
        if isinstance(self.resolved, Unset):
            resolved = UNSET
        else:
            resolved = self.resolved

        callback: None | str | Unset
        if isinstance(self.callback, Unset):
            callback = UNSET
        else:
            callback = self.callback

        callback_note: None | str | Unset
        if isinstance(self.callback_note, Unset):
            callback_note = UNSET
        else:
            callback_note = self.callback_note

        rating: float | None | Unset
        if isinstance(self.rating, Unset):
            rating = UNSET
        else:
            rating = self.rating

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        alert_level: None | str | Unset
        if isinstance(self.alert_level, Unset):
            alert_level = UNSET
        else:
            alert_level = self.alert_level


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if response_id is not UNSET:
            field_dict["responseId"] = response_id
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if group_name is not UNSET:
            field_dict["groupName"] = group_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if responder_name is not UNSET:
            field_dict["responderName"] = responder_name
        if issue is not UNSET:
            field_dict["issue"] = issue
        if waited is not UNSET:
            field_dict["waited"] = waited
        if wait_minutes is not UNSET:
            field_dict["waitMinutes"] = wait_minutes
        if resolved is not UNSET:
            field_dict["resolved"] = resolved
        if callback is not UNSET:
            field_dict["callback"] = callback
        if callback_note is not UNSET:
            field_dict["callbackNote"] = callback_note
        if rating is not UNSET:
            field_dict["rating"] = rating
        if comment is not UNSET:
            field_dict["comment"] = comment
        if alert_level is not UNSET:
            field_dict["alertLevel"] = alert_level

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _response_id = d.pop("responseId", UNSET)
        response_id: UUID | Unset
        if isinstance(_response_id,  Unset):
            response_id = UNSET
        else:
            response_id = UUID(_response_id)




        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_conversation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                conversation_id_type_0 = UUID(data)



                return conversation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        conversation_id = _parse_conversation_id(d.pop("conversationId", UNSET))


        def _parse_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_name = _parse_group_name(d.pop("groupName", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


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


        def _parse_assignee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_name = _parse_assignee_name(d.pop("assigneeName", UNSET))


        def _parse_responder_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        responder_name = _parse_responder_name(d.pop("responderName", UNSET))


        def _parse_issue(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issue = _parse_issue(d.pop("issue", UNSET))


        def _parse_waited(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        waited = _parse_waited(d.pop("waited", UNSET))


        def _parse_wait_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait_minutes = _parse_wait_minutes(d.pop("waitMinutes", UNSET))


        def _parse_resolved(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolved = _parse_resolved(d.pop("resolved", UNSET))


        def _parse_callback(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        callback = _parse_callback(d.pop("callback", UNSET))


        def _parse_callback_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        callback_note = _parse_callback_note(d.pop("callbackNote", UNSET))


        def _parse_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rating = _parse_rating(d.pop("rating", UNSET))


        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        def _parse_alert_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alert_level = _parse_alert_level(d.pop("alertLevel", UNSET))


        survey_group_report_response_dto = cls(
            response_id=response_id,
            submitted_at=submitted_at,
            contact_id=contact_id,
            contact_name=contact_name,
            conversation_id=conversation_id,
            group_name=group_name,
            branch_id=branch_id,
            branch_name=branch_name,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            responder_name=responder_name,
            issue=issue,
            waited=waited,
            wait_minutes=wait_minutes,
            resolved=resolved,
            callback=callback,
            callback_note=callback_note,
            rating=rating,
            comment=comment,
            alert_level=alert_level,
        )

        return survey_group_report_response_dto

