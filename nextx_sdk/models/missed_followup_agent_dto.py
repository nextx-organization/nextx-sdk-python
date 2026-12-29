from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MissedFollowupAgentDto")



@_attrs_define
class MissedFollowupAgentDto:
    

    user_id: UUID | Unset = UNSET
    """ Id tài khoản """
    callbacks: int | Unset = UNSET
    """ Số lần gọi lại """
    within_sla: int | Unset = UNSET
    """ Số lượt đúng hạn """
    median_minutes: int | None | Unset = UNSET
    """ Số phút trung vị """





    def to_dict(self) -> dict[str, Any]:
        user_id: str | Unset = UNSET
        if not isinstance(self.user_id, Unset):
            user_id = str(self.user_id)

        callbacks = self.callbacks

        within_sla = self.within_sla

        median_minutes: int | None | Unset
        if isinstance(self.median_minutes, Unset):
            median_minutes = UNSET
        else:
            median_minutes = self.median_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if callbacks is not UNSET:
            field_dict["callbacks"] = callbacks
        if within_sla is not UNSET:
            field_dict["withinSla"] = within_sla
        if median_minutes is not UNSET:
            field_dict["medianMinutes"] = median_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _user_id = d.pop("userId", UNSET)
        user_id: UUID | Unset
        if isinstance(_user_id,  Unset):
            user_id = UNSET
        else:
            user_id = UUID(_user_id)




        callbacks = d.pop("callbacks", UNSET)

        within_sla = d.pop("withinSla", UNSET)

        def _parse_median_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        median_minutes = _parse_median_minutes(d.pop("medianMinutes", UNSET))


        missed_followup_agent_dto = cls(
            user_id=user_id,
            callbacks=callbacks,
            within_sla=within_sla,
            median_minutes=median_minutes,
        )

        return missed_followup_agent_dto

