from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SubscriptionTimeSlotDto")



@_attrs_define
class SubscriptionTimeSlotDto:
    

    days_of_week: list[str] | None
    """ Các thứ trong tuần """
    is_now: bool
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    start_time: None | str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: None | str | Unset = UNSET
    """ Giờ kết thúc """





    def to_dict(self) -> dict[str, Any]:
        days_of_week: list[str] | None
        if isinstance(self.days_of_week, list):
            days_of_week = self.days_of_week


        else:
            days_of_week = self.days_of_week

        is_now = self.is_now

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "daysOfWeek": days_of_week,
            "isNow": is_now,
        })
        if label is not UNSET:
            field_dict["label"] = label
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_days_of_week(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_of_week_type_0 = cast(list[str], data)

                return days_of_week_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        days_of_week = _parse_days_of_week(d.pop("daysOfWeek"))


        is_now = d.pop("isNow")

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))


        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))


        subscription_time_slot_dto = cls(
            days_of_week=days_of_week,
            is_now=is_now,
            label=label,
            start_time=start_time,
            end_time=end_time,
        )

        return subscription_time_slot_dto

