from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.missed_followup_agent_dto import MissedFollowupAgentDto
  from ..models.missed_followup_date_dto import MissedFollowupDateDto
  from ..models.missed_followup_item_dto import MissedFollowupItemDto
  from ..models.missed_followup_queue_dto import MissedFollowupQueueDto
  from ..models.missed_followup_summary_dto import MissedFollowupSummaryDto
  from ..models.missed_followup_team_dto import MissedFollowupTeamDto
  from ..models.report_period_dto import ReportPeriodDto





T = TypeVar("T", bound="MissedFollowupReportDto")



@_attrs_define
class MissedFollowupReportDto:
    

    period: ReportPeriodDto | Unset = UNSET
    sla_minutes: int | Unset = UNSET
    """ Số phút tối đa phải phản hồi """
    summary: MissedFollowupSummaryDto | Unset = UNSET
    by_agent: list[MissedFollowupAgentDto] | None | Unset = UNSET
    """ Số liệu theo nhân viên """
    by_queue: list[MissedFollowupQueueDto] | None | Unset = UNSET
    """ Số liệu theo nhóm trực """
    by_date: list[MissedFollowupDateDto] | None | Unset = UNSET
    """ Số liệu theo ngày """
    items: list[MissedFollowupItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    items_truncated: bool | Unset = UNSET
    """ Danh sách đã bị cắt bớt vì quá dài """
    scope: None | str | Unset = UNSET
    """ Phạm vi áp dụng """
    teams: list[MissedFollowupTeamDto] | None | Unset = UNSET
    """ Các đội """





    def to_dict(self) -> dict[str, Any]:
        from ..models.missed_followup_agent_dto import MissedFollowupAgentDto # noqa: PLC0415
        from ..models.missed_followup_date_dto import MissedFollowupDateDto # noqa: PLC0415
        from ..models.missed_followup_item_dto import MissedFollowupItemDto # noqa: PLC0415
        from ..models.missed_followup_queue_dto import MissedFollowupQueueDto # noqa: PLC0415
        from ..models.missed_followup_summary_dto import MissedFollowupSummaryDto # noqa: PLC0415
        from ..models.missed_followup_team_dto import MissedFollowupTeamDto # noqa: PLC0415
        from ..models.report_period_dto import ReportPeriodDto # noqa: PLC0415
        period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.to_dict()

        sla_minutes = self.sla_minutes

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        by_agent: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_agent, Unset):
            by_agent = UNSET
        elif isinstance(self.by_agent, list):
            by_agent = []
            for by_agent_type_0_item_data in self.by_agent:
                by_agent_type_0_item = by_agent_type_0_item_data.to_dict()
                by_agent.append(by_agent_type_0_item)


        else:
            by_agent = self.by_agent

        by_queue: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_queue, Unset):
            by_queue = UNSET
        elif isinstance(self.by_queue, list):
            by_queue = []
            for by_queue_type_0_item_data in self.by_queue:
                by_queue_type_0_item = by_queue_type_0_item_data.to_dict()
                by_queue.append(by_queue_type_0_item)


        else:
            by_queue = self.by_queue

        by_date: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_date, Unset):
            by_date = UNSET
        elif isinstance(self.by_date, list):
            by_date = []
            for by_date_type_0_item_data in self.by_date:
                by_date_type_0_item = by_date_type_0_item_data.to_dict()
                by_date.append(by_date_type_0_item)


        else:
            by_date = self.by_date

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        items_truncated = self.items_truncated

        scope: None | str | Unset
        if isinstance(self.scope, Unset):
            scope = UNSET
        else:
            scope = self.scope

        teams: list[dict[str, Any]] | None | Unset
        if isinstance(self.teams, Unset):
            teams = UNSET
        elif isinstance(self.teams, list):
            teams = []
            for teams_type_0_item_data in self.teams:
                teams_type_0_item = teams_type_0_item_data.to_dict()
                teams.append(teams_type_0_item)


        else:
            teams = self.teams


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if period is not UNSET:
            field_dict["period"] = period
        if sla_minutes is not UNSET:
            field_dict["slaMinutes"] = sla_minutes
        if summary is not UNSET:
            field_dict["summary"] = summary
        if by_agent is not UNSET:
            field_dict["byAgent"] = by_agent
        if by_queue is not UNSET:
            field_dict["byQueue"] = by_queue
        if by_date is not UNSET:
            field_dict["byDate"] = by_date
        if items is not UNSET:
            field_dict["items"] = items
        if items_truncated is not UNSET:
            field_dict["itemsTruncated"] = items_truncated
        if scope is not UNSET:
            field_dict["scope"] = scope
        if teams is not UNSET:
            field_dict["teams"] = teams

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.missed_followup_agent_dto import MissedFollowupAgentDto # noqa: PLC0415
        from ..models.missed_followup_date_dto import MissedFollowupDateDto # noqa: PLC0415
        from ..models.missed_followup_item_dto import MissedFollowupItemDto # noqa: PLC0415
        from ..models.missed_followup_queue_dto import MissedFollowupQueueDto # noqa: PLC0415
        from ..models.missed_followup_summary_dto import MissedFollowupSummaryDto # noqa: PLC0415
        from ..models.missed_followup_team_dto import MissedFollowupTeamDto # noqa: PLC0415
        from ..models.report_period_dto import ReportPeriodDto # noqa: PLC0415
        d = dict(src_dict)
        _period = d.pop("period", UNSET)
        period: ReportPeriodDto | Unset
        if isinstance(_period,  Unset):
            period = UNSET
        else:
            period = ReportPeriodDto.from_dict(_period)




        sla_minutes = d.pop("slaMinutes", UNSET)

        _summary = d.pop("summary", UNSET)
        summary: MissedFollowupSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = MissedFollowupSummaryDto.from_dict(_summary)




        def _parse_by_agent(data: object) -> list[MissedFollowupAgentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_agent_type_0 = []
                _by_agent_type_0 = data
                for by_agent_type_0_item_data in (_by_agent_type_0):
                    by_agent_type_0_item = MissedFollowupAgentDto.from_dict(by_agent_type_0_item_data)



                    by_agent_type_0.append(by_agent_type_0_item)

                return by_agent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MissedFollowupAgentDto] | None | Unset, data)

        by_agent = _parse_by_agent(d.pop("byAgent", UNSET))


        def _parse_by_queue(data: object) -> list[MissedFollowupQueueDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_queue_type_0 = []
                _by_queue_type_0 = data
                for by_queue_type_0_item_data in (_by_queue_type_0):
                    by_queue_type_0_item = MissedFollowupQueueDto.from_dict(by_queue_type_0_item_data)



                    by_queue_type_0.append(by_queue_type_0_item)

                return by_queue_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MissedFollowupQueueDto] | None | Unset, data)

        by_queue = _parse_by_queue(d.pop("byQueue", UNSET))


        def _parse_by_date(data: object) -> list[MissedFollowupDateDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_date_type_0 = []
                _by_date_type_0 = data
                for by_date_type_0_item_data in (_by_date_type_0):
                    by_date_type_0_item = MissedFollowupDateDto.from_dict(by_date_type_0_item_data)



                    by_date_type_0.append(by_date_type_0_item)

                return by_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MissedFollowupDateDto] | None | Unset, data)

        by_date = _parse_by_date(d.pop("byDate", UNSET))


        def _parse_items(data: object) -> list[MissedFollowupItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = MissedFollowupItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MissedFollowupItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        items_truncated = d.pop("itemsTruncated", UNSET)

        def _parse_scope(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope = _parse_scope(d.pop("scope", UNSET))


        def _parse_teams(data: object) -> list[MissedFollowupTeamDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                teams_type_0 = []
                _teams_type_0 = data
                for teams_type_0_item_data in (_teams_type_0):
                    teams_type_0_item = MissedFollowupTeamDto.from_dict(teams_type_0_item_data)



                    teams_type_0.append(teams_type_0_item)

                return teams_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MissedFollowupTeamDto] | None | Unset, data)

        teams = _parse_teams(d.pop("teams", UNSET))


        missed_followup_report_dto = cls(
            period=period,
            sla_minutes=sla_minutes,
            summary=summary,
            by_agent=by_agent,
            by_queue=by_queue,
            by_date=by_date,
            items=items,
            items_truncated=items_truncated,
            scope=scope,
            teams=teams,
        )

        return missed_followup_report_dto

