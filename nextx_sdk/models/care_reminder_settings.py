from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CareReminderSettings")



@_attrs_define
class CareReminderSettings:
    

    birthday_enabled: bool | Unset = UNSET
    days_before: int | Unset = UNSET
    fallback_to_leader: bool | Unset = UNSET
    contract_anniversary_enabled: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        birthday_enabled = self.birthday_enabled

        days_before = self.days_before

        fallback_to_leader = self.fallback_to_leader

        contract_anniversary_enabled = self.contract_anniversary_enabled


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if birthday_enabled is not UNSET:
            field_dict["birthdayEnabled"] = birthday_enabled
        if days_before is not UNSET:
            field_dict["daysBefore"] = days_before
        if fallback_to_leader is not UNSET:
            field_dict["fallbackToLeader"] = fallback_to_leader
        if contract_anniversary_enabled is not UNSET:
            field_dict["contractAnniversaryEnabled"] = contract_anniversary_enabled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        birthday_enabled = d.pop("birthdayEnabled", UNSET)

        days_before = d.pop("daysBefore", UNSET)

        fallback_to_leader = d.pop("fallbackToLeader", UNSET)

        contract_anniversary_enabled = d.pop("contractAnniversaryEnabled", UNSET)

        care_reminder_settings = cls(
            birthday_enabled=birthday_enabled,
            days_before=days_before,
            fallback_to_leader=fallback_to_leader,
            contract_anniversary_enabled=contract_anniversary_enabled,
        )

        return care_reminder_settings

