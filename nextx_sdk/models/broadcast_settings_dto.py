from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BroadcastSettingsDto")



@_attrs_define
class BroadcastSettingsDto:
    

    hotline: None | str | Unset = UNSET
    quiet_hour_start: None | str | Unset = UNSET
    quiet_hour_end: None | str | Unset = UNSET
    frequency_cap_count: int | Unset = UNSET
    frequency_cap_days: int | Unset = UNSET
    daily_cap_per_account: int | Unset = UNSET
    auto_pause_error_pct: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        hotline: None | str | Unset
        if isinstance(self.hotline, Unset):
            hotline = UNSET
        else:
            hotline = self.hotline

        quiet_hour_start: None | str | Unset
        if isinstance(self.quiet_hour_start, Unset):
            quiet_hour_start = UNSET
        else:
            quiet_hour_start = self.quiet_hour_start

        quiet_hour_end: None | str | Unset
        if isinstance(self.quiet_hour_end, Unset):
            quiet_hour_end = UNSET
        else:
            quiet_hour_end = self.quiet_hour_end

        frequency_cap_count = self.frequency_cap_count

        frequency_cap_days = self.frequency_cap_days

        daily_cap_per_account = self.daily_cap_per_account

        auto_pause_error_pct = self.auto_pause_error_pct


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if hotline is not UNSET:
            field_dict["hotline"] = hotline
        if quiet_hour_start is not UNSET:
            field_dict["quietHourStart"] = quiet_hour_start
        if quiet_hour_end is not UNSET:
            field_dict["quietHourEnd"] = quiet_hour_end
        if frequency_cap_count is not UNSET:
            field_dict["frequencyCapCount"] = frequency_cap_count
        if frequency_cap_days is not UNSET:
            field_dict["frequencyCapDays"] = frequency_cap_days
        if daily_cap_per_account is not UNSET:
            field_dict["dailyCapPerAccount"] = daily_cap_per_account
        if auto_pause_error_pct is not UNSET:
            field_dict["autoPauseErrorPct"] = auto_pause_error_pct

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_hotline(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hotline = _parse_hotline(d.pop("hotline", UNSET))


        def _parse_quiet_hour_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quiet_hour_start = _parse_quiet_hour_start(d.pop("quietHourStart", UNSET))


        def _parse_quiet_hour_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quiet_hour_end = _parse_quiet_hour_end(d.pop("quietHourEnd", UNSET))


        frequency_cap_count = d.pop("frequencyCapCount", UNSET)

        frequency_cap_days = d.pop("frequencyCapDays", UNSET)

        daily_cap_per_account = d.pop("dailyCapPerAccount", UNSET)

        auto_pause_error_pct = d.pop("autoPauseErrorPct", UNSET)

        broadcast_settings_dto = cls(
            hotline=hotline,
            quiet_hour_start=quiet_hour_start,
            quiet_hour_end=quiet_hour_end,
            frequency_cap_count=frequency_cap_count,
            frequency_cap_days=frequency_cap_days,
            daily_cap_per_account=daily_cap_per_account,
            auto_pause_error_pct=auto_pause_error_pct,
        )

        return broadcast_settings_dto

