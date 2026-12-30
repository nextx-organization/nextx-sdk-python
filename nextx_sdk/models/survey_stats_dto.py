from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SurveyStatsDto")



@_attrs_define
class SurveyStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    draft: int | Unset = UNSET
    """ Số nháp """
    active: int | Unset = UNSET
    """ Số đang hoạt động """
    paused: int | Unset = UNSET
    """ Số khảo sát đang tạm dừng """
    closed: int | Unset = UNSET
    """ Số khảo sát đã đóng """
    total_responses: int | Unset = UNSET
    """ Tổng số câu trả lời """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        draft = self.draft

        active = self.active

        paused = self.paused

        closed = self.closed

        total_responses = self.total_responses


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if draft is not UNSET:
            field_dict["draft"] = draft
        if active is not UNSET:
            field_dict["active"] = active
        if paused is not UNSET:
            field_dict["paused"] = paused
        if closed is not UNSET:
            field_dict["closed"] = closed
        if total_responses is not UNSET:
            field_dict["totalResponses"] = total_responses

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        draft = d.pop("draft", UNSET)

        active = d.pop("active", UNSET)

        paused = d.pop("paused", UNSET)

        closed = d.pop("closed", UNSET)

        total_responses = d.pop("totalResponses", UNSET)

        survey_stats_dto = cls(
            total=total,
            draft=draft,
            active=active,
            paused=paused,
            closed=closed,
            total_responses=total_responses,
        )

        return survey_stats_dto

