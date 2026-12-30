from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AppointmentTemplateDefaultsDto")



@_attrs_define
class AppointmentTemplateDefaultsDto:
    

    confirmation: None | str | Unset = UNSET
    reminder: None | str | Unset = UNSET
    rescheduled: None | str | Unset = UNSET
    cancelled: None | str | Unset = UNSET
    """ Số đã huỷ """





    def to_dict(self) -> dict[str, Any]:
        confirmation: None | str | Unset
        if isinstance(self.confirmation, Unset):
            confirmation = UNSET
        else:
            confirmation = self.confirmation

        reminder: None | str | Unset
        if isinstance(self.reminder, Unset):
            reminder = UNSET
        else:
            reminder = self.reminder

        rescheduled: None | str | Unset
        if isinstance(self.rescheduled, Unset):
            rescheduled = UNSET
        else:
            rescheduled = self.rescheduled

        cancelled: None | str | Unset
        if isinstance(self.cancelled, Unset):
            cancelled = UNSET
        else:
            cancelled = self.cancelled


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if confirmation is not UNSET:
            field_dict["confirmation"] = confirmation
        if reminder is not UNSET:
            field_dict["reminder"] = reminder
        if rescheduled is not UNSET:
            field_dict["rescheduled"] = rescheduled
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_confirmation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confirmation = _parse_confirmation(d.pop("confirmation", UNSET))


        def _parse_reminder(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reminder = _parse_reminder(d.pop("reminder", UNSET))


        def _parse_rescheduled(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rescheduled = _parse_rescheduled(d.pop("rescheduled", UNSET))


        def _parse_cancelled(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancelled = _parse_cancelled(d.pop("cancelled", UNSET))


        appointment_template_defaults_dto = cls(
            confirmation=confirmation,
            reminder=reminder,
            rescheduled=rescheduled,
            cancelled=cancelled,
        )

        return appointment_template_defaults_dto

