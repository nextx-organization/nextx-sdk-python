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






T = TypeVar("T", bound="SatisfactionResponseDto")



@_attrs_define
class SatisfactionResponseDto:
    

    response_id: UUID | Unset = UNSET
    """ Id câu trả lời khảo sát """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    survey_name: None | str | Unset = UNSET
    """ Tên khảo sát """
    survey_type: None | str | Unset = UNSET
    """ Loại khảo sát: `Csat`, `Nps`, `Custom` """
    score: float | Unset = UNSET
    """ Điểm """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """





    def to_dict(self) -> dict[str, Any]:
        response_id: str | Unset = UNSET
        if not isinstance(self.response_id, Unset):
            response_id = str(self.response_id)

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

        survey_name: None | str | Unset
        if isinstance(self.survey_name, Unset):
            survey_name = UNSET
        else:
            survey_name = self.survey_name

        survey_type: None | str | Unset
        if isinstance(self.survey_type, Unset):
            survey_type = UNSET
        else:
            survey_type = self.survey_type

        score = self.score

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if response_id is not UNSET:
            field_dict["responseId"] = response_id
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if survey_name is not UNSET:
            field_dict["surveyName"] = survey_name
        if survey_type is not UNSET:
            field_dict["surveyType"] = survey_type
        if score is not UNSET:
            field_dict["score"] = score
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at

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


        def _parse_survey_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        survey_name = _parse_survey_name(d.pop("surveyName", UNSET))


        def _parse_survey_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        survey_type = _parse_survey_type(d.pop("surveyType", UNSET))


        score = d.pop("score", UNSET)

        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        satisfaction_response_dto = cls(
            response_id=response_id,
            contact_id=contact_id,
            contact_name=contact_name,
            survey_name=survey_name,
            survey_type=survey_type,
            score=score,
            submitted_at=submitted_at,
        )

        return satisfaction_response_dto

