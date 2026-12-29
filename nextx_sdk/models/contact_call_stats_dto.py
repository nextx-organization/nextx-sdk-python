from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ContactCallStatsDto")



@_attrs_define
class ContactCallStatsDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    total_calls: int | Unset = UNSET
    """ Tổng số cuộc gọi """
    last_call_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cuộc gọi gần nhất """
    last_call_direction: None | str | Unset = UNSET
    """ Chiều của cuộc gọi gần nhất """
    last_call_status: None | str | Unset = UNSET
    """ Trạng thái cuộc gọi gần nhất """
    last_call_answered: bool | Unset = UNSET
    """ Cuộc gần nhất có người nghe """
    last_call_talk_duration_sec: int | None | Unset = UNSET
    """ Thời gian đàm thoại cuộc gần nhất, giây """





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        total_calls = self.total_calls

        last_call_at: str | Unset = UNSET
        if not isinstance(self.last_call_at, Unset):
            last_call_at = self.last_call_at.isoformat()

        last_call_direction: None | str | Unset
        if isinstance(self.last_call_direction, Unset):
            last_call_direction = UNSET
        else:
            last_call_direction = self.last_call_direction

        last_call_status: None | str | Unset
        if isinstance(self.last_call_status, Unset):
            last_call_status = UNSET
        else:
            last_call_status = self.last_call_status

        last_call_answered = self.last_call_answered

        last_call_talk_duration_sec: int | None | Unset
        if isinstance(self.last_call_talk_duration_sec, Unset):
            last_call_talk_duration_sec = UNSET
        else:
            last_call_talk_duration_sec = self.last_call_talk_duration_sec


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if total_calls is not UNSET:
            field_dict["totalCalls"] = total_calls
        if last_call_at is not UNSET:
            field_dict["lastCallAt"] = last_call_at
        if last_call_direction is not UNSET:
            field_dict["lastCallDirection"] = last_call_direction
        if last_call_status is not UNSET:
            field_dict["lastCallStatus"] = last_call_status
        if last_call_answered is not UNSET:
            field_dict["lastCallAnswered"] = last_call_answered
        if last_call_talk_duration_sec is not UNSET:
            field_dict["lastCallTalkDurationSec"] = last_call_talk_duration_sec

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        total_calls = d.pop("totalCalls", UNSET)

        _last_call_at = d.pop("lastCallAt", UNSET)
        last_call_at: datetime.datetime | Unset
        if isinstance(_last_call_at,  Unset):
            last_call_at = UNSET
        else:
            last_call_at = datetime.datetime.fromisoformat(_last_call_at)




        def _parse_last_call_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_call_direction = _parse_last_call_direction(d.pop("lastCallDirection", UNSET))


        def _parse_last_call_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_call_status = _parse_last_call_status(d.pop("lastCallStatus", UNSET))


        last_call_answered = d.pop("lastCallAnswered", UNSET)

        def _parse_last_call_talk_duration_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_call_talk_duration_sec = _parse_last_call_talk_duration_sec(d.pop("lastCallTalkDurationSec", UNSET))


        contact_call_stats_dto = cls(
            contact_id=contact_id,
            total_calls=total_calls,
            last_call_at=last_call_at,
            last_call_direction=last_call_direction,
            last_call_status=last_call_status,
            last_call_answered=last_call_answered,
            last_call_talk_duration_sec=last_call_talk_duration_sec,
        )

        return contact_call_stats_dto

