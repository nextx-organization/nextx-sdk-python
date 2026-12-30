from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AgentsKpisDto")



@_attrs_define
class AgentsKpisDto:
    

    online_count: int | Unset = UNSET
    total_agents: int | Unset = UNSET
    avg_open_per_online_agent: float | Unset = UNSET
    avg_csat: float | None | Unset = UNSET
    total_online_seconds: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        online_count = self.online_count

        total_agents = self.total_agents

        avg_open_per_online_agent = self.avg_open_per_online_agent

        avg_csat: float | None | Unset
        if isinstance(self.avg_csat, Unset):
            avg_csat = UNSET
        else:
            avg_csat = self.avg_csat

        total_online_seconds = self.total_online_seconds


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if online_count is not UNSET:
            field_dict["onlineCount"] = online_count
        if total_agents is not UNSET:
            field_dict["totalAgents"] = total_agents
        if avg_open_per_online_agent is not UNSET:
            field_dict["avgOpenPerOnlineAgent"] = avg_open_per_online_agent
        if avg_csat is not UNSET:
            field_dict["avgCsat"] = avg_csat
        if total_online_seconds is not UNSET:
            field_dict["totalOnlineSeconds"] = total_online_seconds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        online_count = d.pop("onlineCount", UNSET)

        total_agents = d.pop("totalAgents", UNSET)

        avg_open_per_online_agent = d.pop("avgOpenPerOnlineAgent", UNSET)

        def _parse_avg_csat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_csat = _parse_avg_csat(d.pop("avgCsat", UNSET))


        total_online_seconds = d.pop("totalOnlineSeconds", UNSET)

        agents_kpis_dto = cls(
            online_count=online_count,
            total_agents=total_agents,
            avg_open_per_online_agent=avg_open_per_online_agent,
            avg_csat=avg_csat,
            total_online_seconds=total_online_seconds,
        )

        return agents_kpis_dto

