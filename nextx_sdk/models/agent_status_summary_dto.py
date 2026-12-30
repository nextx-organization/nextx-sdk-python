from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AgentStatusSummaryDto")



@_attrs_define
class AgentStatusSummaryDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    available: int | Unset = UNSET
    """ Số người sẵn sàng nhận cuộc """
    on_call: int | Unset = UNSET
    """ Số người đang nghe máy """
    paused: int | Unset = UNSET
    """ Số người đang tạm nghỉ """
    acw: int | Unset = UNSET
    """ Số người đang ghi chú sau cuộc gọi """
    offline: int | Unset = UNSET
    """ Số người ngoại tuyến """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        available = self.available

        on_call = self.on_call

        paused = self.paused

        acw = self.acw

        offline = self.offline


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if available is not UNSET:
            field_dict["available"] = available
        if on_call is not UNSET:
            field_dict["onCall"] = on_call
        if paused is not UNSET:
            field_dict["paused"] = paused
        if acw is not UNSET:
            field_dict["acw"] = acw
        if offline is not UNSET:
            field_dict["offline"] = offline

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        available = d.pop("available", UNSET)

        on_call = d.pop("onCall", UNSET)

        paused = d.pop("paused", UNSET)

        acw = d.pop("acw", UNSET)

        offline = d.pop("offline", UNSET)

        agent_status_summary_dto = cls(
            total=total,
            available=available,
            on_call=on_call,
            paused=paused,
            acw=acw,
            offline=offline,
        )

        return agent_status_summary_dto

