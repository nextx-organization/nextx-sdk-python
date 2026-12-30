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
  from ..models.survey_group_report_response_dto import SurveyGroupReportResponseDto
  from ..models.survey_group_report_row_dto import SurveyGroupReportRowDto
  from ..models.survey_group_report_totals_dto import SurveyGroupReportTotalsDto
  from ..models.survey_group_silent_dto import SurveyGroupSilentDto





T = TypeVar("T", bound="SurveyGroupReportDto")



@_attrs_define
class SurveyGroupReportDto:
    

    survey_id: UUID | Unset = UNSET
    """ Id khảo sát """
    from_: datetime.date | Unset = UNSET
    """ Từ ngày """
    to: datetime.date | Unset = UNSET
    """ Đến ngày """
    totals: SurveyGroupReportTotalsDto | Unset = UNSET
    by_branch: list[SurveyGroupReportRowDto] | None | Unset = UNSET
    """ Chia theo chi nhánh """
    by_assignee: list[SurveyGroupReportRowDto] | None | Unset = UNSET
    """ Chia theo người phụ trách """
    by_day: list[SurveyGroupReportRowDto] | None | Unset = UNSET
    """ Số liệu theo ngày """
    responses: list[SurveyGroupReportResponseDto] | None | Unset = UNSET
    """ Các câu trả lời trong kỳ """
    silent: list[SurveyGroupSilentDto] | None | Unset = UNSET
    """ Các nhóm chat được gửi nhưng chưa trả lời """





    def to_dict(self) -> dict[str, Any]:
        from ..models.survey_group_report_response_dto import SurveyGroupReportResponseDto # noqa: PLC0415
        from ..models.survey_group_report_row_dto import SurveyGroupReportRowDto # noqa: PLC0415
        from ..models.survey_group_report_totals_dto import SurveyGroupReportTotalsDto # noqa: PLC0415
        from ..models.survey_group_silent_dto import SurveyGroupSilentDto # noqa: PLC0415
        survey_id: str | Unset = UNSET
        if not isinstance(self.survey_id, Unset):
            survey_id = str(self.survey_id)

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        totals: dict[str, Any] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = self.totals.to_dict()

        by_branch: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_branch, Unset):
            by_branch = UNSET
        elif isinstance(self.by_branch, list):
            by_branch = []
            for by_branch_type_0_item_data in self.by_branch:
                by_branch_type_0_item = by_branch_type_0_item_data.to_dict()
                by_branch.append(by_branch_type_0_item)


        else:
            by_branch = self.by_branch

        by_assignee: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_assignee, Unset):
            by_assignee = UNSET
        elif isinstance(self.by_assignee, list):
            by_assignee = []
            for by_assignee_type_0_item_data in self.by_assignee:
                by_assignee_type_0_item = by_assignee_type_0_item_data.to_dict()
                by_assignee.append(by_assignee_type_0_item)


        else:
            by_assignee = self.by_assignee

        by_day: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_day, Unset):
            by_day = UNSET
        elif isinstance(self.by_day, list):
            by_day = []
            for by_day_type_0_item_data in self.by_day:
                by_day_type_0_item = by_day_type_0_item_data.to_dict()
                by_day.append(by_day_type_0_item)


        else:
            by_day = self.by_day

        responses: list[dict[str, Any]] | None | Unset
        if isinstance(self.responses, Unset):
            responses = UNSET
        elif isinstance(self.responses, list):
            responses = []
            for responses_type_0_item_data in self.responses:
                responses_type_0_item = responses_type_0_item_data.to_dict()
                responses.append(responses_type_0_item)


        else:
            responses = self.responses

        silent: list[dict[str, Any]] | None | Unset
        if isinstance(self.silent, Unset):
            silent = UNSET
        elif isinstance(self.silent, list):
            silent = []
            for silent_type_0_item_data in self.silent:
                silent_type_0_item = silent_type_0_item_data.to_dict()
                silent.append(silent_type_0_item)


        else:
            silent = self.silent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if survey_id is not UNSET:
            field_dict["surveyId"] = survey_id
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if totals is not UNSET:
            field_dict["totals"] = totals
        if by_branch is not UNSET:
            field_dict["byBranch"] = by_branch
        if by_assignee is not UNSET:
            field_dict["byAssignee"] = by_assignee
        if by_day is not UNSET:
            field_dict["byDay"] = by_day
        if responses is not UNSET:
            field_dict["responses"] = responses
        if silent is not UNSET:
            field_dict["silent"] = silent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.survey_group_report_response_dto import SurveyGroupReportResponseDto # noqa: PLC0415
        from ..models.survey_group_report_row_dto import SurveyGroupReportRowDto # noqa: PLC0415
        from ..models.survey_group_report_totals_dto import SurveyGroupReportTotalsDto # noqa: PLC0415
        from ..models.survey_group_silent_dto import SurveyGroupSilentDto # noqa: PLC0415
        d = dict(src_dict)
        _survey_id = d.pop("surveyId", UNSET)
        survey_id: UUID | Unset
        if isinstance(_survey_id,  Unset):
            survey_id = UNSET
        else:
            survey_id = UUID(_survey_id)




        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)




        _to = d.pop("to", UNSET)
        to: datetime.date | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = datetime.date.fromisoformat(_to)




        _totals = d.pop("totals", UNSET)
        totals: SurveyGroupReportTotalsDto | Unset
        if isinstance(_totals,  Unset):
            totals = UNSET
        else:
            totals = SurveyGroupReportTotalsDto.from_dict(_totals)




        def _parse_by_branch(data: object) -> list[SurveyGroupReportRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_branch_type_0 = []
                _by_branch_type_0 = data
                for by_branch_type_0_item_data in (_by_branch_type_0):
                    by_branch_type_0_item = SurveyGroupReportRowDto.from_dict(by_branch_type_0_item_data)



                    by_branch_type_0.append(by_branch_type_0_item)

                return by_branch_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SurveyGroupReportRowDto] | None | Unset, data)

        by_branch = _parse_by_branch(d.pop("byBranch", UNSET))


        def _parse_by_assignee(data: object) -> list[SurveyGroupReportRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_assignee_type_0 = []
                _by_assignee_type_0 = data
                for by_assignee_type_0_item_data in (_by_assignee_type_0):
                    by_assignee_type_0_item = SurveyGroupReportRowDto.from_dict(by_assignee_type_0_item_data)



                    by_assignee_type_0.append(by_assignee_type_0_item)

                return by_assignee_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SurveyGroupReportRowDto] | None | Unset, data)

        by_assignee = _parse_by_assignee(d.pop("byAssignee", UNSET))


        def _parse_by_day(data: object) -> list[SurveyGroupReportRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_day_type_0 = []
                _by_day_type_0 = data
                for by_day_type_0_item_data in (_by_day_type_0):
                    by_day_type_0_item = SurveyGroupReportRowDto.from_dict(by_day_type_0_item_data)



                    by_day_type_0.append(by_day_type_0_item)

                return by_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SurveyGroupReportRowDto] | None | Unset, data)

        by_day = _parse_by_day(d.pop("byDay", UNSET))


        def _parse_responses(data: object) -> list[SurveyGroupReportResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                responses_type_0 = []
                _responses_type_0 = data
                for responses_type_0_item_data in (_responses_type_0):
                    responses_type_0_item = SurveyGroupReportResponseDto.from_dict(responses_type_0_item_data)



                    responses_type_0.append(responses_type_0_item)

                return responses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SurveyGroupReportResponseDto] | None | Unset, data)

        responses = _parse_responses(d.pop("responses", UNSET))


        def _parse_silent(data: object) -> list[SurveyGroupSilentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                silent_type_0 = []
                _silent_type_0 = data
                for silent_type_0_item_data in (_silent_type_0):
                    silent_type_0_item = SurveyGroupSilentDto.from_dict(silent_type_0_item_data)



                    silent_type_0.append(silent_type_0_item)

                return silent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SurveyGroupSilentDto] | None | Unset, data)

        silent = _parse_silent(d.pop("silent", UNSET))


        survey_group_report_dto = cls(
            survey_id=survey_id,
            from_=from_,
            to=to,
            totals=totals,
            by_branch=by_branch,
            by_assignee=by_assignee,
            by_day=by_day,
            responses=responses,
            silent=silent,
        )

        return survey_group_report_dto

