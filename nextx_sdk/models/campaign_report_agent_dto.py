from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CampaignReportAgentDto")



@_attrs_define
class CampaignReportAgentDto:
    

    agent_id: UUID | Unset = UNSET
    """ Id nhân viên tổng đài """
    name: None | str | Unset = UNSET
    """ Tên """
    answered: int | Unset = UNSET
    """ Số cuộc đã nghe """
    missed_rings: int | Unset = UNSET
    """ Số lần đổ chuông không nhấc máy """
    talk_sec: int | Unset = UNSET
    """ Thời gian đàm thoại, giây """
    interested: int | Unset = UNSET
    """ Số khách quan tâm """
    no_result: int | Unset = UNSET
    """ Số cuộc chưa ghi kết quả """
    ready_sec: int | Unset = UNSET
    """ Thời gian sẵn sàng, giây """
    break_count: int | Unset = UNSET
    """ Số lần nghỉ """
    break_sec: int | Unset = UNSET
    """ Tổng thời gian nghỉ, giây """
    longest_break_sec: int | Unset = UNSET
    """ Lần nghỉ dài nhất, giây """





    def to_dict(self) -> dict[str, Any]:
        agent_id: str | Unset = UNSET
        if not isinstance(self.agent_id, Unset):
            agent_id = str(self.agent_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        answered = self.answered

        missed_rings = self.missed_rings

        talk_sec = self.talk_sec

        interested = self.interested

        no_result = self.no_result

        ready_sec = self.ready_sec

        break_count = self.break_count

        break_sec = self.break_sec

        longest_break_sec = self.longest_break_sec


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if name is not UNSET:
            field_dict["name"] = name
        if answered is not UNSET:
            field_dict["answered"] = answered
        if missed_rings is not UNSET:
            field_dict["missedRings"] = missed_rings
        if talk_sec is not UNSET:
            field_dict["talkSec"] = talk_sec
        if interested is not UNSET:
            field_dict["interested"] = interested
        if no_result is not UNSET:
            field_dict["noResult"] = no_result
        if ready_sec is not UNSET:
            field_dict["readySec"] = ready_sec
        if break_count is not UNSET:
            field_dict["breakCount"] = break_count
        if break_sec is not UNSET:
            field_dict["breakSec"] = break_sec
        if longest_break_sec is not UNSET:
            field_dict["longestBreakSec"] = longest_break_sec

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _agent_id = d.pop("agentId", UNSET)
        agent_id: UUID | Unset
        if isinstance(_agent_id,  Unset):
            agent_id = UNSET
        else:
            agent_id = UUID(_agent_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        answered = d.pop("answered", UNSET)

        missed_rings = d.pop("missedRings", UNSET)

        talk_sec = d.pop("talkSec", UNSET)

        interested = d.pop("interested", UNSET)

        no_result = d.pop("noResult", UNSET)

        ready_sec = d.pop("readySec", UNSET)

        break_count = d.pop("breakCount", UNSET)

        break_sec = d.pop("breakSec", UNSET)

        longest_break_sec = d.pop("longestBreakSec", UNSET)

        campaign_report_agent_dto = cls(
            agent_id=agent_id,
            name=name,
            answered=answered,
            missed_rings=missed_rings,
            talk_sec=talk_sec,
            interested=interested,
            no_result=no_result,
            ready_sec=ready_sec,
            break_count=break_count,
            break_sec=break_sec,
            longest_break_sec=longest_break_sec,
        )

        return campaign_report_agent_dto

