from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingPolicyDto")



@_attrs_define
class BookingPolicyDto:
    

    consumer_hold_minutes: int | None | Unset = UNSET
    booking_reminder_enabled: bool | Unset = UNSET
    booking_reminder_minutes_before: int | Unset = UNSET
    booking_reminder_channels: list[str] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        consumer_hold_minutes: int | None | Unset
        if isinstance(self.consumer_hold_minutes, Unset):
            consumer_hold_minutes = UNSET
        else:
            consumer_hold_minutes = self.consumer_hold_minutes

        booking_reminder_enabled = self.booking_reminder_enabled

        booking_reminder_minutes_before = self.booking_reminder_minutes_before

        booking_reminder_channels: list[str] | None | Unset
        if isinstance(self.booking_reminder_channels, Unset):
            booking_reminder_channels = UNSET
        elif isinstance(self.booking_reminder_channels, list):
            booking_reminder_channels = self.booking_reminder_channels


        else:
            booking_reminder_channels = self.booking_reminder_channels


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if consumer_hold_minutes is not UNSET:
            field_dict["consumerHoldMinutes"] = consumer_hold_minutes
        if booking_reminder_enabled is not UNSET:
            field_dict["bookingReminderEnabled"] = booking_reminder_enabled
        if booking_reminder_minutes_before is not UNSET:
            field_dict["bookingReminderMinutesBefore"] = booking_reminder_minutes_before
        if booking_reminder_channels is not UNSET:
            field_dict["bookingReminderChannels"] = booking_reminder_channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_consumer_hold_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        consumer_hold_minutes = _parse_consumer_hold_minutes(d.pop("consumerHoldMinutes", UNSET))


        booking_reminder_enabled = d.pop("bookingReminderEnabled", UNSET)

        booking_reminder_minutes_before = d.pop("bookingReminderMinutesBefore", UNSET)

        def _parse_booking_reminder_channels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                booking_reminder_channels_type_0 = cast(list[str], data)

                return booking_reminder_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        booking_reminder_channels = _parse_booking_reminder_channels(d.pop("bookingReminderChannels", UNSET))


        booking_policy_dto = cls(
            consumer_hold_minutes=consumer_hold_minutes,
            booking_reminder_enabled=booking_reminder_enabled,
            booking_reminder_minutes_before=booking_reminder_minutes_before,
            booking_reminder_channels=booking_reminder_channels,
        )

        return booking_policy_dto

