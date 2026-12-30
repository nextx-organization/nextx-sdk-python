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
  from ..models.survey_response_answer_dto import SurveyResponseAnswerDto





T = TypeVar("T", bound="SurveyResponseDetailDto")



@_attrs_define
class SurveyResponseDetailDto:
    

    response_id: UUID | Unset = UNSET
    """ Id câu trả lời khảo sát """
    survey_id: UUID | Unset = UNSET
    """ Id khảo sát """
    survey_name: None | str | Unset = UNSET
    """ Tên khảo sát """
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
    responder_label: None | str | Unset = UNSET
    """ Tên người trả lời để hiển thị """
    assignee_label: None | str | Unset = UNSET
    """ Tên người phụ trách để hiển thị """
    region_label: None | str | Unset = UNSET
    """ Tên vùng để hiển thị """
    link_sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi đường dẫn khảo sát """
    wait_minutes: int | None | Unset = UNSET
    """ Số phút khách chờ """
    rating: float | None | Unset = UNSET
    """ Đánh giá """
    alert_level: None | str | Unset = UNSET
    """ Mức cảnh báo: `ok` ổn, `callback` cần gọi lại, `review` cần xem lại, `urgent` cần xử lý ngay """
    answers: list[SurveyResponseAnswerDto] | None | Unset = UNSET
    """ Từng câu hỏi và câu trả lời """
    first_message_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tin nhắn đầu tiên của lần hỗ trợ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.survey_response_answer_dto import SurveyResponseAnswerDto # noqa: PLC0415
        response_id: str | Unset = UNSET
        if not isinstance(self.response_id, Unset):
            response_id = str(self.response_id)

        survey_id: str | Unset = UNSET
        if not isinstance(self.survey_id, Unset):
            survey_id = str(self.survey_id)

        survey_name: None | str | Unset
        if isinstance(self.survey_name, Unset):
            survey_name = UNSET
        else:
            survey_name = self.survey_name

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

        responder_label: None | str | Unset
        if isinstance(self.responder_label, Unset):
            responder_label = UNSET
        else:
            responder_label = self.responder_label

        assignee_label: None | str | Unset
        if isinstance(self.assignee_label, Unset):
            assignee_label = UNSET
        else:
            assignee_label = self.assignee_label

        region_label: None | str | Unset
        if isinstance(self.region_label, Unset):
            region_label = UNSET
        else:
            region_label = self.region_label

        link_sent_at: None | str | Unset
        if isinstance(self.link_sent_at, Unset):
            link_sent_at = UNSET
        elif isinstance(self.link_sent_at, datetime.datetime):
            link_sent_at = self.link_sent_at.isoformat()
        else:
            link_sent_at = self.link_sent_at

        wait_minutes: int | None | Unset
        if isinstance(self.wait_minutes, Unset):
            wait_minutes = UNSET
        else:
            wait_minutes = self.wait_minutes

        rating: float | None | Unset
        if isinstance(self.rating, Unset):
            rating = UNSET
        else:
            rating = self.rating

        alert_level: None | str | Unset
        if isinstance(self.alert_level, Unset):
            alert_level = UNSET
        else:
            alert_level = self.alert_level

        answers: list[dict[str, Any]] | None | Unset
        if isinstance(self.answers, Unset):
            answers = UNSET
        elif isinstance(self.answers, list):
            answers = []
            for answers_type_0_item_data in self.answers:
                answers_type_0_item = answers_type_0_item_data.to_dict()
                answers.append(answers_type_0_item)


        else:
            answers = self.answers

        first_message_at: None | str | Unset
        if isinstance(self.first_message_at, Unset):
            first_message_at = UNSET
        elif isinstance(self.first_message_at, datetime.datetime):
            first_message_at = self.first_message_at.isoformat()
        else:
            first_message_at = self.first_message_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if response_id is not UNSET:
            field_dict["responseId"] = response_id
        if survey_id is not UNSET:
            field_dict["surveyId"] = survey_id
        if survey_name is not UNSET:
            field_dict["surveyName"] = survey_name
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
        if responder_label is not UNSET:
            field_dict["responderLabel"] = responder_label
        if assignee_label is not UNSET:
            field_dict["assigneeLabel"] = assignee_label
        if region_label is not UNSET:
            field_dict["regionLabel"] = region_label
        if link_sent_at is not UNSET:
            field_dict["linkSentAt"] = link_sent_at
        if wait_minutes is not UNSET:
            field_dict["waitMinutes"] = wait_minutes
        if rating is not UNSET:
            field_dict["rating"] = rating
        if alert_level is not UNSET:
            field_dict["alertLevel"] = alert_level
        if answers is not UNSET:
            field_dict["answers"] = answers
        if first_message_at is not UNSET:
            field_dict["firstMessageAt"] = first_message_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.survey_response_answer_dto import SurveyResponseAnswerDto # noqa: PLC0415
        d = dict(src_dict)
        _response_id = d.pop("responseId", UNSET)
        response_id: UUID | Unset
        if isinstance(_response_id,  Unset):
            response_id = UNSET
        else:
            response_id = UUID(_response_id)




        _survey_id = d.pop("surveyId", UNSET)
        survey_id: UUID | Unset
        if isinstance(_survey_id,  Unset):
            survey_id = UNSET
        else:
            survey_id = UUID(_survey_id)




        def _parse_survey_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        survey_name = _parse_survey_name(d.pop("surveyName", UNSET))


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


        def _parse_responder_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        responder_label = _parse_responder_label(d.pop("responderLabel", UNSET))


        def _parse_assignee_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_label = _parse_assignee_label(d.pop("assigneeLabel", UNSET))


        def _parse_region_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region_label = _parse_region_label(d.pop("regionLabel", UNSET))


        def _parse_link_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                link_sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return link_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        link_sent_at = _parse_link_sent_at(d.pop("linkSentAt", UNSET))


        def _parse_wait_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait_minutes = _parse_wait_minutes(d.pop("waitMinutes", UNSET))


        def _parse_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rating = _parse_rating(d.pop("rating", UNSET))


        def _parse_alert_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alert_level = _parse_alert_level(d.pop("alertLevel", UNSET))


        def _parse_answers(data: object) -> list[SurveyResponseAnswerDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                answers_type_0 = []
                _answers_type_0 = data
                for answers_type_0_item_data in (_answers_type_0):
                    answers_type_0_item = SurveyResponseAnswerDto.from_dict(answers_type_0_item_data)



                    answers_type_0.append(answers_type_0_item)

                return answers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SurveyResponseAnswerDto] | None | Unset, data)

        answers = _parse_answers(d.pop("answers", UNSET))


        def _parse_first_message_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_message_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_message_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_message_at = _parse_first_message_at(d.pop("firstMessageAt", UNSET))


        survey_response_detail_dto = cls(
            response_id=response_id,
            survey_id=survey_id,
            survey_name=survey_name,
            submitted_at=submitted_at,
            contact_id=contact_id,
            contact_name=contact_name,
            conversation_id=conversation_id,
            group_name=group_name,
            responder_label=responder_label,
            assignee_label=assignee_label,
            region_label=region_label,
            link_sent_at=link_sent_at,
            wait_minutes=wait_minutes,
            rating=rating,
            alert_level=alert_level,
            answers=answers,
            first_message_at=first_message_at,
        )

        return survey_response_detail_dto

