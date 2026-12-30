from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MissedFollowupDateDto")



@_attrs_define
class MissedFollowupDateDto:
    

    date: None | str | Unset = UNSET
    """ Ngày """
    episodes: int | Unset = UNSET
    """ Số lượt gọi nhỡ, gộp theo khách """
    within_sla: int | Unset = UNSET
    """ Số lượt đúng hạn """
    open_: int | Unset = UNSET
    """ Số đang mở """





    def to_dict(self) -> dict[str, Any]:
        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        episodes = self.episodes

        within_sla = self.within_sla

        open_ = self.open_


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if episodes is not UNSET:
            field_dict["episodes"] = episodes
        if within_sla is not UNSET:
            field_dict["withinSla"] = within_sla
        if open_ is not UNSET:
            field_dict["open"] = open_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        episodes = d.pop("episodes", UNSET)

        within_sla = d.pop("withinSla", UNSET)

        open_ = d.pop("open", UNSET)

        missed_followup_date_dto = cls(
            date=date,
            episodes=episodes,
            within_sla=within_sla,
            open_=open_,
        )

        return missed_followup_date_dto

