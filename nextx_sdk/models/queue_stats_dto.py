from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="QueueStatsDto")



@_attrs_define
class QueueStatsDto:
    

    total_calls: int | Unset = UNSET
    """ Tổng số cuộc gọi """
    answered_calls: int | Unset = UNSET
    """ Số cuộc đã nghe """
    abandoned_calls: int | Unset = UNSET
    """ Số cuộc khách bỏ """





    def to_dict(self) -> dict[str, Any]:
        total_calls = self.total_calls

        answered_calls = self.answered_calls

        abandoned_calls = self.abandoned_calls


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_calls is not UNSET:
            field_dict["totalCalls"] = total_calls
        if answered_calls is not UNSET:
            field_dict["answeredCalls"] = answered_calls
        if abandoned_calls is not UNSET:
            field_dict["abandonedCalls"] = abandoned_calls

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_calls = d.pop("totalCalls", UNSET)

        answered_calls = d.pop("answeredCalls", UNSET)

        abandoned_calls = d.pop("abandonedCalls", UNSET)

        queue_stats_dto = cls(
            total_calls=total_calls,
            answered_calls=answered_calls,
            abandoned_calls=abandoned_calls,
        )

        return queue_stats_dto

