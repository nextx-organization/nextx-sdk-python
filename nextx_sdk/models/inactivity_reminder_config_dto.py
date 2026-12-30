from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="InactivityReminderConfigDto")



@_attrs_define
class InactivityReminderConfigDto:
    

    enabled: bool
    """ Đang bật nhắc """
    days: int
    """ Số ngày """





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        days = self.days


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "enabled": enabled,
            "days": days,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        days = d.pop("days")

        inactivity_reminder_config_dto = cls(
            enabled=enabled,
            days=days,
        )

        return inactivity_reminder_config_dto

