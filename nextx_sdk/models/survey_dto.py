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
  from ..models.survey_dto_custom_fields_type_0 import SurveyDtoCustomFieldsType0





T = TypeVar("T", bound="SurveyDto")



@_attrs_define
class SurveyDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    survey_type: None | str | Unset = UNSET
    """ Loại khảo sát: `CSAT`, `NPS`, `CUSTOM` """
    trigger_event: None | str | Unset = UNSET
    """ Sự kiện làm khảo sát được gửi, `null` khi gửi tay """
    questions: None | str | Unset = UNSET
    """ Các câu hỏi, dạng chuỗi JSON """
    settings: None | str | Unset = UNSET
    """ Cài đặt khảo sát, dạng chuỗi JSON """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    custom_fields: None | SurveyDtoCustomFieldsType0 | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    score_question_id: None | str | Unset = UNSET
    """ Mã câu hỏi dùng để tính điểm, `null` là lấy trung bình các câu dạng số """
    trigger_delay_minutes: int | None | Unset = UNSET
    """ Chờ bao nhiêu phút sau sự kiện mới gửi, `null` hoặc `0` là gửi ngay """





    def to_dict(self) -> dict[str, Any]:
        from ..models.survey_dto_custom_fields_type_0 import SurveyDtoCustomFieldsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        survey_type: None | str | Unset
        if isinstance(self.survey_type, Unset):
            survey_type = UNSET
        else:
            survey_type = self.survey_type

        trigger_event: None | str | Unset
        if isinstance(self.trigger_event, Unset):
            trigger_event = UNSET
        else:
            trigger_event = self.trigger_event

        questions: None | str | Unset
        if isinstance(self.questions, Unset):
            questions = UNSET
        else:
            questions = self.questions

        settings: None | str | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        else:
            settings = self.settings

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, SurveyDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        score_question_id: None | str | Unset
        if isinstance(self.score_question_id, Unset):
            score_question_id = UNSET
        else:
            score_question_id = self.score_question_id

        trigger_delay_minutes: int | None | Unset
        if isinstance(self.trigger_delay_minutes, Unset):
            trigger_delay_minutes = UNSET
        else:
            trigger_delay_minutes = self.trigger_delay_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if survey_type is not UNSET:
            field_dict["surveyType"] = survey_type
        if trigger_event is not UNSET:
            field_dict["triggerEvent"] = trigger_event
        if questions is not UNSET:
            field_dict["questions"] = questions
        if settings is not UNSET:
            field_dict["settings"] = settings
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if score_question_id is not UNSET:
            field_dict["scoreQuestionId"] = score_question_id
        if trigger_delay_minutes is not UNSET:
            field_dict["triggerDelayMinutes"] = trigger_delay_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.survey_dto_custom_fields_type_0 import SurveyDtoCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_survey_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        survey_type = _parse_survey_type(d.pop("surveyType", UNSET))


        def _parse_trigger_event(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_event = _parse_trigger_event(d.pop("triggerEvent", UNSET))


        def _parse_questions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        questions = _parse_questions(d.pop("questions", UNSET))


        def _parse_settings(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_custom_fields(data: object) -> None | SurveyDtoCustomFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = SurveyDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SurveyDtoCustomFieldsType0 | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_score_question_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        score_question_id = _parse_score_question_id(d.pop("scoreQuestionId", UNSET))


        def _parse_trigger_delay_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trigger_delay_minutes = _parse_trigger_delay_minutes(d.pop("triggerDelayMinutes", UNSET))


        survey_dto = cls(
            id=id,
            name=name,
            survey_type=survey_type,
            trigger_event=trigger_event,
            questions=questions,
            settings=settings,
            status=status,
            created_at=created_at,
            custom_fields=custom_fields,
            score_question_id=score_question_id,
            trigger_delay_minutes=trigger_delay_minutes,
        )

        return survey_dto

