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






T = TypeVar("T", bound="SurveyResponseDto")



@_attrs_define
class SurveyResponseDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    survey_id: UUID | Unset = UNSET
    """ Id khảo sát """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    answers: None | str | Unset = UNSET
    """ Các câu trả lời, dạng chuỗi JSON """
    score: float | Unset = UNSET
    """ Điểm """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        survey_id: str | Unset = UNSET
        if not isinstance(self.survey_id, Unset):
            survey_id = str(self.survey_id)

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        answers: None | str | Unset
        if isinstance(self.answers, Unset):
            answers = UNSET
        else:
            answers = self.answers

        score = self.score

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if survey_id is not UNSET:
            field_dict["surveyId"] = survey_id
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if answers is not UNSET:
            field_dict["answers"] = answers
        if score is not UNSET:
            field_dict["score"] = score
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at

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




        _survey_id = d.pop("surveyId", UNSET)
        survey_id: UUID | Unset
        if isinstance(_survey_id,  Unset):
            survey_id = UNSET
        else:
            survey_id = UUID(_survey_id)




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


        def _parse_answers(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        answers = _parse_answers(d.pop("answers", UNSET))


        score = d.pop("score", UNSET)

        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        survey_response_dto = cls(
            id=id,
            survey_id=survey_id,
            contact_id=contact_id,
            answers=answers,
            score=score,
            submitted_at=submitted_at,
        )

        return survey_response_dto

