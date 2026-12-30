from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AutomationSettingsDto")



@_attrs_define
class AutomationSettingsDto:
    

    max_emails_per_contact_per_day: int | Unset = UNSET
    global_frequency_cap_hours: int | Unset = UNSET
    default_timezone: None | str | Unset = UNSET
    """ Múi giờ mặc định """





    def to_dict(self) -> dict[str, Any]:
        max_emails_per_contact_per_day = self.max_emails_per_contact_per_day

        global_frequency_cap_hours = self.global_frequency_cap_hours

        default_timezone: None | str | Unset
        if isinstance(self.default_timezone, Unset):
            default_timezone = UNSET
        else:
            default_timezone = self.default_timezone


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if max_emails_per_contact_per_day is not UNSET:
            field_dict["maxEmailsPerContactPerDay"] = max_emails_per_contact_per_day
        if global_frequency_cap_hours is not UNSET:
            field_dict["globalFrequencyCapHours"] = global_frequency_cap_hours
        if default_timezone is not UNSET:
            field_dict["defaultTimezone"] = default_timezone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_emails_per_contact_per_day = d.pop("maxEmailsPerContactPerDay", UNSET)

        global_frequency_cap_hours = d.pop("globalFrequencyCapHours", UNSET)

        def _parse_default_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_timezone = _parse_default_timezone(d.pop("defaultTimezone", UNSET))


        automation_settings_dto = cls(
            max_emails_per_contact_per_day=max_emails_per_contact_per_day,
            global_frequency_cap_hours=global_frequency_cap_hours,
            default_timezone=default_timezone,
        )

        return automation_settings_dto

