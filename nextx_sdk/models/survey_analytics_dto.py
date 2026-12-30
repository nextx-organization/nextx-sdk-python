from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SurveyAnalyticsDto")



@_attrs_define
class SurveyAnalyticsDto:
    

    survey_id: UUID | Unset = UNSET
    """ Id khảo sát """
    survey_type: None | str | Unset = UNSET
    """ Loại khảo sát: `CSAT`, `NPS`, `CUSTOM` """
    total_responses: int | Unset = UNSET
    """ Tổng số câu trả lời """
    average_score: float | None | Unset = UNSET
    """ Điểm trung bình """
    promoters: int | None | Unset = UNSET
    """ Số người sẵn lòng giới thiệu (9 đến 10 điểm) """
    passives: int | None | Unset = UNSET
    """ Số người trung lập (7 đến 8 điểm) """
    detractors: int | None | Unset = UNSET
    """ Số người không hài lòng (0 đến 6 điểm) """
    nps_score: float | None | Unset = UNSET
    """ Điểm sẵn lòng giới thiệu, từ -100 đến 100 """





    def to_dict(self) -> dict[str, Any]:
        survey_id: str | Unset = UNSET
        if not isinstance(self.survey_id, Unset):
            survey_id = str(self.survey_id)

        survey_type: None | str | Unset
        if isinstance(self.survey_type, Unset):
            survey_type = UNSET
        else:
            survey_type = self.survey_type

        total_responses = self.total_responses

        average_score: float | None | Unset
        if isinstance(self.average_score, Unset):
            average_score = UNSET
        else:
            average_score = self.average_score

        promoters: int | None | Unset
        if isinstance(self.promoters, Unset):
            promoters = UNSET
        else:
            promoters = self.promoters

        passives: int | None | Unset
        if isinstance(self.passives, Unset):
            passives = UNSET
        else:
            passives = self.passives

        detractors: int | None | Unset
        if isinstance(self.detractors, Unset):
            detractors = UNSET
        else:
            detractors = self.detractors

        nps_score: float | None | Unset
        if isinstance(self.nps_score, Unset):
            nps_score = UNSET
        else:
            nps_score = self.nps_score


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if survey_id is not UNSET:
            field_dict["surveyId"] = survey_id
        if survey_type is not UNSET:
            field_dict["surveyType"] = survey_type
        if total_responses is not UNSET:
            field_dict["totalResponses"] = total_responses
        if average_score is not UNSET:
            field_dict["averageScore"] = average_score
        if promoters is not UNSET:
            field_dict["promoters"] = promoters
        if passives is not UNSET:
            field_dict["passives"] = passives
        if detractors is not UNSET:
            field_dict["detractors"] = detractors
        if nps_score is not UNSET:
            field_dict["npsScore"] = nps_score

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _survey_id = d.pop("surveyId", UNSET)
        survey_id: UUID | Unset
        if isinstance(_survey_id,  Unset):
            survey_id = UNSET
        else:
            survey_id = UUID(_survey_id)




        def _parse_survey_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        survey_type = _parse_survey_type(d.pop("surveyType", UNSET))


        total_responses = d.pop("totalResponses", UNSET)

        def _parse_average_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        average_score = _parse_average_score(d.pop("averageScore", UNSET))


        def _parse_promoters(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        promoters = _parse_promoters(d.pop("promoters", UNSET))


        def _parse_passives(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        passives = _parse_passives(d.pop("passives", UNSET))


        def _parse_detractors(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        detractors = _parse_detractors(d.pop("detractors", UNSET))


        def _parse_nps_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        nps_score = _parse_nps_score(d.pop("npsScore", UNSET))


        survey_analytics_dto = cls(
            survey_id=survey_id,
            survey_type=survey_type,
            total_responses=total_responses,
            average_score=average_score,
            promoters=promoters,
            passives=passives,
            detractors=detractors,
            nps_score=nps_score,
        )

        return survey_analytics_dto

