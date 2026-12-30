from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MissedFollowupSummaryDto")



@_attrs_define
class MissedFollowupSummaryDto:
    

    missed_calls: int | Unset = UNSET
    """ Số cuộc nhỡ """
    episodes: int | Unset = UNSET
    """ Số lượt gọi nhỡ, gộp theo khách """
    called_back_within_sla: int | Unset = UNSET
    """ Số lượt gọi lại đúng hạn """
    called_back_late: int | Unset = UNSET
    """ Số lượt gọi lại trễ hạn """
    customer_called_again: int | Unset = UNSET
    """ Số khách tự gọi lại """
    open_: int | Unset = UNSET
    """ Số đang mở """
    within_sla_rate: float | Unset = UNSET
    """ Tỷ lệ đúng hạn, % """
    median_minutes_to_callback: int | None | Unset = UNSET
    """ Số phút trung vị đến khi gọi lại """
    episodes_with_crm_contact: int | Unset = UNSET
    """ Số lượt nhỡ có khách trong CRM """





    def to_dict(self) -> dict[str, Any]:
        missed_calls = self.missed_calls

        episodes = self.episodes

        called_back_within_sla = self.called_back_within_sla

        called_back_late = self.called_back_late

        customer_called_again = self.customer_called_again

        open_ = self.open_

        within_sla_rate = self.within_sla_rate

        median_minutes_to_callback: int | None | Unset
        if isinstance(self.median_minutes_to_callback, Unset):
            median_minutes_to_callback = UNSET
        else:
            median_minutes_to_callback = self.median_minutes_to_callback

        episodes_with_crm_contact = self.episodes_with_crm_contact


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if missed_calls is not UNSET:
            field_dict["missedCalls"] = missed_calls
        if episodes is not UNSET:
            field_dict["episodes"] = episodes
        if called_back_within_sla is not UNSET:
            field_dict["calledBackWithinSla"] = called_back_within_sla
        if called_back_late is not UNSET:
            field_dict["calledBackLate"] = called_back_late
        if customer_called_again is not UNSET:
            field_dict["customerCalledAgain"] = customer_called_again
        if open_ is not UNSET:
            field_dict["open"] = open_
        if within_sla_rate is not UNSET:
            field_dict["withinSlaRate"] = within_sla_rate
        if median_minutes_to_callback is not UNSET:
            field_dict["medianMinutesToCallback"] = median_minutes_to_callback
        if episodes_with_crm_contact is not UNSET:
            field_dict["episodesWithCrmContact"] = episodes_with_crm_contact

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        missed_calls = d.pop("missedCalls", UNSET)

        episodes = d.pop("episodes", UNSET)

        called_back_within_sla = d.pop("calledBackWithinSla", UNSET)

        called_back_late = d.pop("calledBackLate", UNSET)

        customer_called_again = d.pop("customerCalledAgain", UNSET)

        open_ = d.pop("open", UNSET)

        within_sla_rate = d.pop("withinSlaRate", UNSET)

        def _parse_median_minutes_to_callback(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        median_minutes_to_callback = _parse_median_minutes_to_callback(d.pop("medianMinutesToCallback", UNSET))


        episodes_with_crm_contact = d.pop("episodesWithCrmContact", UNSET)

        missed_followup_summary_dto = cls(
            missed_calls=missed_calls,
            episodes=episodes,
            called_back_within_sla=called_back_within_sla,
            called_back_late=called_back_late,
            customer_called_again=customer_called_again,
            open_=open_,
            within_sla_rate=within_sla_rate,
            median_minutes_to_callback=median_minutes_to_callback,
            episodes_with_crm_contact=episodes_with_crm_contact,
        )

        return missed_followup_summary_dto

