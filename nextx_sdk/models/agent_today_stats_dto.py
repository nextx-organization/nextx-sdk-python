from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AgentTodayStatsDto")



@_attrs_define
class AgentTodayStatsDto:
    

    total_calls: int | Unset = UNSET
    """ Tổng số cuộc gọi """
    answered_calls: int | Unset = UNSET
    """ Số cuộc đã nghe """
    avg_talk_time_sec: int | Unset = UNSET
    """ Thời gian đàm thoại trung bình, giây """





    def to_dict(self) -> dict[str, Any]:
        total_calls = self.total_calls

        answered_calls = self.answered_calls

        avg_talk_time_sec = self.avg_talk_time_sec


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_calls is not UNSET:
            field_dict["totalCalls"] = total_calls
        if answered_calls is not UNSET:
            field_dict["answeredCalls"] = answered_calls
        if avg_talk_time_sec is not UNSET:
            field_dict["avgTalkTimeSec"] = avg_talk_time_sec

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_calls = d.pop("totalCalls", UNSET)

        answered_calls = d.pop("answeredCalls", UNSET)

        avg_talk_time_sec = d.pop("avgTalkTimeSec", UNSET)

        agent_today_stats_dto = cls(
            total_calls=total_calls,
            answered_calls=answered_calls,
            avg_talk_time_sec=avg_talk_time_sec,
        )

        return agent_today_stats_dto

