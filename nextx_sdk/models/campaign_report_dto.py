from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.campaign_report_agent_dto import CampaignReportAgentDto
  from ..models.campaign_report_batch_dto import CampaignReportBatchDto
  from ..models.campaign_run_dto import CampaignRunDto





T = TypeVar("T", bound="CampaignReportDto")



@_attrs_define
class CampaignReportDto:
    

    by_agent: list[CampaignReportAgentDto] | None | Unset = UNSET
    """ Số liệu theo nhân viên """
    by_batch: list[CampaignReportBatchDto] | None | Unset = UNSET
    """ Số liệu theo lượt nhập """
    runs: list[CampaignRunDto] | None | Unset = UNSET
    """ Các lượt chạy """





    def to_dict(self) -> dict[str, Any]:
        from ..models.campaign_report_agent_dto import CampaignReportAgentDto # noqa: PLC0415
        from ..models.campaign_report_batch_dto import CampaignReportBatchDto # noqa: PLC0415
        from ..models.campaign_run_dto import CampaignRunDto # noqa: PLC0415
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

        by_batch: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_batch, Unset):
            by_batch = UNSET
        elif isinstance(self.by_batch, list):
            by_batch = []
            for by_batch_type_0_item_data in self.by_batch:
                by_batch_type_0_item = by_batch_type_0_item_data.to_dict()
                by_batch.append(by_batch_type_0_item)


        else:
            by_batch = self.by_batch

        runs: list[dict[str, Any]] | None | Unset
        if isinstance(self.runs, Unset):
            runs = UNSET
        elif isinstance(self.runs, list):
            runs = []
            for runs_type_0_item_data in self.runs:
                runs_type_0_item = runs_type_0_item_data.to_dict()
                runs.append(runs_type_0_item)


        else:
            runs = self.runs


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if by_agent is not UNSET:
            field_dict["byAgent"] = by_agent
        if by_batch is not UNSET:
            field_dict["byBatch"] = by_batch
        if runs is not UNSET:
            field_dict["runs"] = runs

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_report_agent_dto import CampaignReportAgentDto # noqa: PLC0415
        from ..models.campaign_report_batch_dto import CampaignReportBatchDto # noqa: PLC0415
        from ..models.campaign_run_dto import CampaignRunDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_by_agent(data: object) -> list[CampaignReportAgentDto] | None | Unset:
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
                    by_agent_type_0_item = CampaignReportAgentDto.from_dict(by_agent_type_0_item_data)



                    by_agent_type_0.append(by_agent_type_0_item)

                return by_agent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CampaignReportAgentDto] | None | Unset, data)

        by_agent = _parse_by_agent(d.pop("byAgent", UNSET))


        def _parse_by_batch(data: object) -> list[CampaignReportBatchDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_batch_type_0 = []
                _by_batch_type_0 = data
                for by_batch_type_0_item_data in (_by_batch_type_0):
                    by_batch_type_0_item = CampaignReportBatchDto.from_dict(by_batch_type_0_item_data)



                    by_batch_type_0.append(by_batch_type_0_item)

                return by_batch_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CampaignReportBatchDto] | None | Unset, data)

        by_batch = _parse_by_batch(d.pop("byBatch", UNSET))


        def _parse_runs(data: object) -> list[CampaignRunDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                runs_type_0 = []
                _runs_type_0 = data
                for runs_type_0_item_data in (_runs_type_0):
                    runs_type_0_item = CampaignRunDto.from_dict(runs_type_0_item_data)



                    runs_type_0.append(runs_type_0_item)

                return runs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CampaignRunDto] | None | Unset, data)

        runs = _parse_runs(d.pop("runs", UNSET))


        campaign_report_dto = cls(
            by_agent=by_agent,
            by_batch=by_batch,
            runs=runs,
        )

        return campaign_report_dto

