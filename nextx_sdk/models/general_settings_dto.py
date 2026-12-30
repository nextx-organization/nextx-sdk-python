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

if TYPE_CHECKING:
  from ..models.general_settings_dto_auto_lead_channel_rules_type_0 import GeneralSettingsDtoAutoLeadChannelRulesType0





T = TypeVar("T", bound="GeneralSettingsDto")



@_attrs_define
class GeneralSettingsDto:
    

    auto_assign: bool | Unset = UNSET
    max_chats_per_agent: int | Unset = UNSET
    working_hours_start: None | str | Unset = UNSET
    working_hours_end: None | str | Unset = UNSET
    history_retention_days: int | Unset = UNSET
    auto_reassign_enabled: bool | Unset = UNSET
    reassign_idle_minutes: int | Unset = UNSET
    reassign_max_attempts: int | Unset = UNSET
    dormant_reassign_enabled: bool | Unset = UNSET
    dormant_reassign_hours: int | Unset = UNSET
    timezone_id: None | str | Unset = UNSET
    clear_tags_on_reopen: bool | Unset = UNSET
    auto_assign_comments: bool | Unset = UNSET
    ad_welcome_enabled: bool | Unset = UNSET
    ad_welcome_message: None | str | Unset = UNSET
    sla_enabled: bool | Unset = UNSET
    sla_warning_minutes: int | Unset = UNSET
    auto_enrich_contact_enabled: bool | Unset = UNSET
    """ Tự bổ sung thông tin khách """
    auto_lead_condition: None | str | Unset = UNSET
    business_hours_sla_enabled: bool | Unset = UNSET
    working_days: None | str | Unset = UNSET
    resolution_sla_enabled: bool | Unset = UNSET
    resolution_sla_minutes: int | Unset = UNSET
    auto_translate_outbound_enabled: bool | Unset = UNSET
    auto_lead_channel_rules: GeneralSettingsDtoAutoLeadChannelRulesType0 | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    updated_by: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.general_settings_dto_auto_lead_channel_rules_type_0 import GeneralSettingsDtoAutoLeadChannelRulesType0 # noqa: PLC0415
        auto_assign = self.auto_assign

        max_chats_per_agent = self.max_chats_per_agent

        working_hours_start: None | str | Unset
        if isinstance(self.working_hours_start, Unset):
            working_hours_start = UNSET
        else:
            working_hours_start = self.working_hours_start

        working_hours_end: None | str | Unset
        if isinstance(self.working_hours_end, Unset):
            working_hours_end = UNSET
        else:
            working_hours_end = self.working_hours_end

        history_retention_days = self.history_retention_days

        auto_reassign_enabled = self.auto_reassign_enabled

        reassign_idle_minutes = self.reassign_idle_minutes

        reassign_max_attempts = self.reassign_max_attempts

        dormant_reassign_enabled = self.dormant_reassign_enabled

        dormant_reassign_hours = self.dormant_reassign_hours

        timezone_id: None | str | Unset
        if isinstance(self.timezone_id, Unset):
            timezone_id = UNSET
        else:
            timezone_id = self.timezone_id

        clear_tags_on_reopen = self.clear_tags_on_reopen

        auto_assign_comments = self.auto_assign_comments

        ad_welcome_enabled = self.ad_welcome_enabled

        ad_welcome_message: None | str | Unset
        if isinstance(self.ad_welcome_message, Unset):
            ad_welcome_message = UNSET
        else:
            ad_welcome_message = self.ad_welcome_message

        sla_enabled = self.sla_enabled

        sla_warning_minutes = self.sla_warning_minutes

        auto_enrich_contact_enabled = self.auto_enrich_contact_enabled

        auto_lead_condition: None | str | Unset
        if isinstance(self.auto_lead_condition, Unset):
            auto_lead_condition = UNSET
        else:
            auto_lead_condition = self.auto_lead_condition

        business_hours_sla_enabled = self.business_hours_sla_enabled

        working_days: None | str | Unset
        if isinstance(self.working_days, Unset):
            working_days = UNSET
        else:
            working_days = self.working_days

        resolution_sla_enabled = self.resolution_sla_enabled

        resolution_sla_minutes = self.resolution_sla_minutes

        auto_translate_outbound_enabled = self.auto_translate_outbound_enabled

        auto_lead_channel_rules: dict[str, Any] | None | Unset
        if isinstance(self.auto_lead_channel_rules, Unset):
            auto_lead_channel_rules = UNSET
        elif isinstance(self.auto_lead_channel_rules, GeneralSettingsDtoAutoLeadChannelRulesType0):
            auto_lead_channel_rules = self.auto_lead_channel_rules.to_dict()
        else:
            auto_lead_channel_rules = self.auto_lead_channel_rules

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        updated_by: None | str | Unset
        if isinstance(self.updated_by, Unset):
            updated_by = UNSET
        elif isinstance(self.updated_by, UUID):
            updated_by = str(self.updated_by)
        else:
            updated_by = self.updated_by


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if auto_assign is not UNSET:
            field_dict["autoAssign"] = auto_assign
        if max_chats_per_agent is not UNSET:
            field_dict["maxChatsPerAgent"] = max_chats_per_agent
        if working_hours_start is not UNSET:
            field_dict["workingHoursStart"] = working_hours_start
        if working_hours_end is not UNSET:
            field_dict["workingHoursEnd"] = working_hours_end
        if history_retention_days is not UNSET:
            field_dict["historyRetentionDays"] = history_retention_days
        if auto_reassign_enabled is not UNSET:
            field_dict["autoReassignEnabled"] = auto_reassign_enabled
        if reassign_idle_minutes is not UNSET:
            field_dict["reassignIdleMinutes"] = reassign_idle_minutes
        if reassign_max_attempts is not UNSET:
            field_dict["reassignMaxAttempts"] = reassign_max_attempts
        if dormant_reassign_enabled is not UNSET:
            field_dict["dormantReassignEnabled"] = dormant_reassign_enabled
        if dormant_reassign_hours is not UNSET:
            field_dict["dormantReassignHours"] = dormant_reassign_hours
        if timezone_id is not UNSET:
            field_dict["timezoneId"] = timezone_id
        if clear_tags_on_reopen is not UNSET:
            field_dict["clearTagsOnReopen"] = clear_tags_on_reopen
        if auto_assign_comments is not UNSET:
            field_dict["autoAssignComments"] = auto_assign_comments
        if ad_welcome_enabled is not UNSET:
            field_dict["adWelcomeEnabled"] = ad_welcome_enabled
        if ad_welcome_message is not UNSET:
            field_dict["adWelcomeMessage"] = ad_welcome_message
        if sla_enabled is not UNSET:
            field_dict["slaEnabled"] = sla_enabled
        if sla_warning_minutes is not UNSET:
            field_dict["slaWarningMinutes"] = sla_warning_minutes
        if auto_enrich_contact_enabled is not UNSET:
            field_dict["autoEnrichContactEnabled"] = auto_enrich_contact_enabled
        if auto_lead_condition is not UNSET:
            field_dict["autoLeadCondition"] = auto_lead_condition
        if business_hours_sla_enabled is not UNSET:
            field_dict["businessHoursSlaEnabled"] = business_hours_sla_enabled
        if working_days is not UNSET:
            field_dict["workingDays"] = working_days
        if resolution_sla_enabled is not UNSET:
            field_dict["resolutionSlaEnabled"] = resolution_sla_enabled
        if resolution_sla_minutes is not UNSET:
            field_dict["resolutionSlaMinutes"] = resolution_sla_minutes
        if auto_translate_outbound_enabled is not UNSET:
            field_dict["autoTranslateOutboundEnabled"] = auto_translate_outbound_enabled
        if auto_lead_channel_rules is not UNSET:
            field_dict["autoLeadChannelRules"] = auto_lead_channel_rules
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.general_settings_dto_auto_lead_channel_rules_type_0 import GeneralSettingsDtoAutoLeadChannelRulesType0 # noqa: PLC0415
        d = dict(src_dict)
        auto_assign = d.pop("autoAssign", UNSET)

        max_chats_per_agent = d.pop("maxChatsPerAgent", UNSET)

        def _parse_working_hours_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        working_hours_start = _parse_working_hours_start(d.pop("workingHoursStart", UNSET))


        def _parse_working_hours_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        working_hours_end = _parse_working_hours_end(d.pop("workingHoursEnd", UNSET))


        history_retention_days = d.pop("historyRetentionDays", UNSET)

        auto_reassign_enabled = d.pop("autoReassignEnabled", UNSET)

        reassign_idle_minutes = d.pop("reassignIdleMinutes", UNSET)

        reassign_max_attempts = d.pop("reassignMaxAttempts", UNSET)

        dormant_reassign_enabled = d.pop("dormantReassignEnabled", UNSET)

        dormant_reassign_hours = d.pop("dormantReassignHours", UNSET)

        def _parse_timezone_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone_id = _parse_timezone_id(d.pop("timezoneId", UNSET))


        clear_tags_on_reopen = d.pop("clearTagsOnReopen", UNSET)

        auto_assign_comments = d.pop("autoAssignComments", UNSET)

        ad_welcome_enabled = d.pop("adWelcomeEnabled", UNSET)

        def _parse_ad_welcome_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_welcome_message = _parse_ad_welcome_message(d.pop("adWelcomeMessage", UNSET))


        sla_enabled = d.pop("slaEnabled", UNSET)

        sla_warning_minutes = d.pop("slaWarningMinutes", UNSET)

        auto_enrich_contact_enabled = d.pop("autoEnrichContactEnabled", UNSET)

        def _parse_auto_lead_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auto_lead_condition = _parse_auto_lead_condition(d.pop("autoLeadCondition", UNSET))


        business_hours_sla_enabled = d.pop("businessHoursSlaEnabled", UNSET)

        def _parse_working_days(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        working_days = _parse_working_days(d.pop("workingDays", UNSET))


        resolution_sla_enabled = d.pop("resolutionSlaEnabled", UNSET)

        resolution_sla_minutes = d.pop("resolutionSlaMinutes", UNSET)

        auto_translate_outbound_enabled = d.pop("autoTranslateOutboundEnabled", UNSET)

        def _parse_auto_lead_channel_rules(data: object) -> GeneralSettingsDtoAutoLeadChannelRulesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                auto_lead_channel_rules_type_0 = GeneralSettingsDtoAutoLeadChannelRulesType0.from_dict(data)



                return auto_lead_channel_rules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GeneralSettingsDtoAutoLeadChannelRulesType0 | None | Unset, data)

        auto_lead_channel_rules = _parse_auto_lead_channel_rules(d.pop("autoLeadChannelRules", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        def _parse_updated_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_by_type_0 = UUID(data)



                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        updated_by = _parse_updated_by(d.pop("updatedBy", UNSET))


        general_settings_dto = cls(
            auto_assign=auto_assign,
            max_chats_per_agent=max_chats_per_agent,
            working_hours_start=working_hours_start,
            working_hours_end=working_hours_end,
            history_retention_days=history_retention_days,
            auto_reassign_enabled=auto_reassign_enabled,
            reassign_idle_minutes=reassign_idle_minutes,
            reassign_max_attempts=reassign_max_attempts,
            dormant_reassign_enabled=dormant_reassign_enabled,
            dormant_reassign_hours=dormant_reassign_hours,
            timezone_id=timezone_id,
            clear_tags_on_reopen=clear_tags_on_reopen,
            auto_assign_comments=auto_assign_comments,
            ad_welcome_enabled=ad_welcome_enabled,
            ad_welcome_message=ad_welcome_message,
            sla_enabled=sla_enabled,
            sla_warning_minutes=sla_warning_minutes,
            auto_enrich_contact_enabled=auto_enrich_contact_enabled,
            auto_lead_condition=auto_lead_condition,
            business_hours_sla_enabled=business_hours_sla_enabled,
            working_days=working_days,
            resolution_sla_enabled=resolution_sla_enabled,
            resolution_sla_minutes=resolution_sla_minutes,
            auto_translate_outbound_enabled=auto_translate_outbound_enabled,
            auto_lead_channel_rules=auto_lead_channel_rules,
            updated_at=updated_at,
            updated_by=updated_by,
        )

        return general_settings_dto

