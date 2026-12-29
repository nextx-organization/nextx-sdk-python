from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ComplianceSettingsDto")



@_attrs_define
class ComplianceSettingsDto:
    

    require_unsubscribe_link: bool | Unset = UNSET
    double_optin_enabled: bool | Unset = UNSET
    contact_event_retention_days: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        require_unsubscribe_link = self.require_unsubscribe_link

        double_optin_enabled = self.double_optin_enabled

        contact_event_retention_days = self.contact_event_retention_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if require_unsubscribe_link is not UNSET:
            field_dict["requireUnsubscribeLink"] = require_unsubscribe_link
        if double_optin_enabled is not UNSET:
            field_dict["doubleOptinEnabled"] = double_optin_enabled
        if contact_event_retention_days is not UNSET:
            field_dict["contactEventRetentionDays"] = contact_event_retention_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        require_unsubscribe_link = d.pop("requireUnsubscribeLink", UNSET)

        double_optin_enabled = d.pop("doubleOptinEnabled", UNSET)

        contact_event_retention_days = d.pop("contactEventRetentionDays", UNSET)

        compliance_settings_dto = cls(
            require_unsubscribe_link=require_unsubscribe_link,
            double_optin_enabled=double_optin_enabled,
            contact_event_retention_days=contact_event_retention_days,
        )

        return compliance_settings_dto

