from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.appointment_template_defaults_dto import AppointmentTemplateDefaultsDto





T = TypeVar("T", bound="AppointmentSettingsDto")



@_attrs_define
class AppointmentSettingsDto:
    

    customer_offsets_minutes: list[int] | None | Unset = UNSET
    staff_reminder_minutes: int | Unset = UNSET
    default_duration_minutes: int | Unset = UNSET
    default_meeting_provider: None | str | Unset = UNSET
    zalo_native_reminder: bool | Unset = UNSET
    send_confirmation: bool | Unset = UNSET
    respect_quiet_hours: bool | Unset = UNSET
    confirmation_template: None | str | Unset = UNSET
    reminder_template: None | str | Unset = UNSET
    rescheduled_template: None | str | Unset = UNSET
    cancelled_template: None | str | Unset = UNSET
    built_in: AppointmentTemplateDefaultsDto | Unset = UNSET
    sync_zalo_app_reminders: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment_template_defaults_dto import AppointmentTemplateDefaultsDto # noqa: PLC0415
        customer_offsets_minutes: list[int] | None | Unset
        if isinstance(self.customer_offsets_minutes, Unset):
            customer_offsets_minutes = UNSET
        elif isinstance(self.customer_offsets_minutes, list):
            customer_offsets_minutes = self.customer_offsets_minutes


        else:
            customer_offsets_minutes = self.customer_offsets_minutes

        staff_reminder_minutes = self.staff_reminder_minutes

        default_duration_minutes = self.default_duration_minutes

        default_meeting_provider: None | str | Unset
        if isinstance(self.default_meeting_provider, Unset):
            default_meeting_provider = UNSET
        else:
            default_meeting_provider = self.default_meeting_provider

        zalo_native_reminder = self.zalo_native_reminder

        send_confirmation = self.send_confirmation

        respect_quiet_hours = self.respect_quiet_hours

        confirmation_template: None | str | Unset
        if isinstance(self.confirmation_template, Unset):
            confirmation_template = UNSET
        else:
            confirmation_template = self.confirmation_template

        reminder_template: None | str | Unset
        if isinstance(self.reminder_template, Unset):
            reminder_template = UNSET
        else:
            reminder_template = self.reminder_template

        rescheduled_template: None | str | Unset
        if isinstance(self.rescheduled_template, Unset):
            rescheduled_template = UNSET
        else:
            rescheduled_template = self.rescheduled_template

        cancelled_template: None | str | Unset
        if isinstance(self.cancelled_template, Unset):
            cancelled_template = UNSET
        else:
            cancelled_template = self.cancelled_template

        built_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.built_in, Unset):
            built_in = self.built_in.to_dict()

        sync_zalo_app_reminders = self.sync_zalo_app_reminders


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if customer_offsets_minutes is not UNSET:
            field_dict["customerOffsetsMinutes"] = customer_offsets_minutes
        if staff_reminder_minutes is not UNSET:
            field_dict["staffReminderMinutes"] = staff_reminder_minutes
        if default_duration_minutes is not UNSET:
            field_dict["defaultDurationMinutes"] = default_duration_minutes
        if default_meeting_provider is not UNSET:
            field_dict["defaultMeetingProvider"] = default_meeting_provider
        if zalo_native_reminder is not UNSET:
            field_dict["zaloNativeReminder"] = zalo_native_reminder
        if send_confirmation is not UNSET:
            field_dict["sendConfirmation"] = send_confirmation
        if respect_quiet_hours is not UNSET:
            field_dict["respectQuietHours"] = respect_quiet_hours
        if confirmation_template is not UNSET:
            field_dict["confirmationTemplate"] = confirmation_template
        if reminder_template is not UNSET:
            field_dict["reminderTemplate"] = reminder_template
        if rescheduled_template is not UNSET:
            field_dict["rescheduledTemplate"] = rescheduled_template
        if cancelled_template is not UNSET:
            field_dict["cancelledTemplate"] = cancelled_template
        if built_in is not UNSET:
            field_dict["builtIn"] = built_in
        if sync_zalo_app_reminders is not UNSET:
            field_dict["syncZaloAppReminders"] = sync_zalo_app_reminders

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment_template_defaults_dto import AppointmentTemplateDefaultsDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_customer_offsets_minutes(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                customer_offsets_minutes_type_0 = cast(list[int], data)

                return customer_offsets_minutes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        customer_offsets_minutes = _parse_customer_offsets_minutes(d.pop("customerOffsetsMinutes", UNSET))


        staff_reminder_minutes = d.pop("staffReminderMinutes", UNSET)

        default_duration_minutes = d.pop("defaultDurationMinutes", UNSET)

        def _parse_default_meeting_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_meeting_provider = _parse_default_meeting_provider(d.pop("defaultMeetingProvider", UNSET))


        zalo_native_reminder = d.pop("zaloNativeReminder", UNSET)

        send_confirmation = d.pop("sendConfirmation", UNSET)

        respect_quiet_hours = d.pop("respectQuietHours", UNSET)

        def _parse_confirmation_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confirmation_template = _parse_confirmation_template(d.pop("confirmationTemplate", UNSET))


        def _parse_reminder_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reminder_template = _parse_reminder_template(d.pop("reminderTemplate", UNSET))


        def _parse_rescheduled_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rescheduled_template = _parse_rescheduled_template(d.pop("rescheduledTemplate", UNSET))


        def _parse_cancelled_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancelled_template = _parse_cancelled_template(d.pop("cancelledTemplate", UNSET))


        _built_in = d.pop("builtIn", UNSET)
        built_in: AppointmentTemplateDefaultsDto | Unset
        if isinstance(_built_in,  Unset):
            built_in = UNSET
        else:
            built_in = AppointmentTemplateDefaultsDto.from_dict(_built_in)




        sync_zalo_app_reminders = d.pop("syncZaloAppReminders", UNSET)

        appointment_settings_dto = cls(
            customer_offsets_minutes=customer_offsets_minutes,
            staff_reminder_minutes=staff_reminder_minutes,
            default_duration_minutes=default_duration_minutes,
            default_meeting_provider=default_meeting_provider,
            zalo_native_reminder=zalo_native_reminder,
            send_confirmation=send_confirmation,
            respect_quiet_hours=respect_quiet_hours,
            confirmation_template=confirmation_template,
            reminder_template=reminder_template,
            rescheduled_template=rescheduled_template,
            cancelled_template=cancelled_template,
            built_in=built_in,
            sync_zalo_app_reminders=sync_zalo_app_reminders,
        )

        return appointment_settings_dto

