from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.agent_status_item_dto import AgentStatusItemDto
  from ..models.agent_status_summary_dto import AgentStatusSummaryDto





T = TypeVar("T", bound="AgentStatusBoardDto")



@_attrs_define
class AgentStatusBoardDto:
    

    agents: list[AgentStatusItemDto] | None | Unset = UNSET
    """ Danh sách nhân viên """
    summary: AgentStatusSummaryDto | Unset = UNSET
    as_of: datetime.datetime | Unset = UNSET
    """ Số liệu tính đến thời điểm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_status_item_dto import AgentStatusItemDto # noqa: PLC0415
        from ..models.agent_status_summary_dto import AgentStatusSummaryDto # noqa: PLC0415
        agents: list[dict[str, Any]] | None | Unset
        if isinstance(self.agents, Unset):
            agents = UNSET
        elif isinstance(self.agents, list):
            agents = []
            for agents_type_0_item_data in self.agents:
                agents_type_0_item = agents_type_0_item_data.to_dict()
                agents.append(agents_type_0_item)


        else:
            agents = self.agents

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        as_of: str | Unset = UNSET
        if not isinstance(self.as_of, Unset):
            as_of = self.as_of.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if agents is not UNSET:
            field_dict["agents"] = agents
        if summary is not UNSET:
            field_dict["summary"] = summary
        if as_of is not UNSET:
            field_dict["asOf"] = as_of

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_status_item_dto import AgentStatusItemDto # noqa: PLC0415
        from ..models.agent_status_summary_dto import AgentStatusSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_agents(data: object) -> list[AgentStatusItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = []
                _agents_type_0 = data
                for agents_type_0_item_data in (_agents_type_0):
                    agents_type_0_item = AgentStatusItemDto.from_dict(agents_type_0_item_data)



                    agents_type_0.append(agents_type_0_item)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentStatusItemDto] | None | Unset, data)

        agents = _parse_agents(d.pop("agents", UNSET))


        _summary = d.pop("summary", UNSET)
        summary: AgentStatusSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = AgentStatusSummaryDto.from_dict(_summary)




        _as_of = d.pop("asOf", UNSET)
        as_of: datetime.datetime | Unset
        if isinstance(_as_of,  Unset):
            as_of = UNSET
        else:
            as_of = datetime.datetime.fromisoformat(_as_of)




        agent_status_board_dto = cls(
            agents=agents,
            summary=summary,
            as_of=as_of,
        )

        return agent_status_board_dto

