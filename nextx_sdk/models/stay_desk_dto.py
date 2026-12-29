from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="StayDeskDto")



@_attrs_define
class StayDeskDto:
    

    require_shift: bool | Unset = UNSET
    time_fix_minutes: int | Unset = UNSET
    leave_reminder_minutes: int | Unset = UNSET
    suggest_now: bool | Unset = UNSET
    cancel_reasons: list[str] | None | Unset = UNSET
    online_bell: bool | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        require_shift = self.require_shift

        time_fix_minutes = self.time_fix_minutes

        leave_reminder_minutes = self.leave_reminder_minutes

        suggest_now = self.suggest_now

        cancel_reasons: list[str] | None | Unset
        if isinstance(self.cancel_reasons, Unset):
            cancel_reasons = UNSET
        elif isinstance(self.cancel_reasons, list):
            cancel_reasons = self.cancel_reasons


        else:
            cancel_reasons = self.cancel_reasons

        online_bell: bool | None | Unset
        if isinstance(self.online_bell, Unset):
            online_bell = UNSET
        else:
            online_bell = self.online_bell


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if require_shift is not UNSET:
            field_dict["requireShift"] = require_shift
        if time_fix_minutes is not UNSET:
            field_dict["timeFixMinutes"] = time_fix_minutes
        if leave_reminder_minutes is not UNSET:
            field_dict["leaveReminderMinutes"] = leave_reminder_minutes
        if suggest_now is not UNSET:
            field_dict["suggestNow"] = suggest_now
        if cancel_reasons is not UNSET:
            field_dict["cancelReasons"] = cancel_reasons
        if online_bell is not UNSET:
            field_dict["onlineBell"] = online_bell

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        require_shift = d.pop("requireShift", UNSET)

        time_fix_minutes = d.pop("timeFixMinutes", UNSET)

        leave_reminder_minutes = d.pop("leaveReminderMinutes", UNSET)

        suggest_now = d.pop("suggestNow", UNSET)

        def _parse_cancel_reasons(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cancel_reasons_type_0 = cast(list[str], data)

                return cancel_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cancel_reasons = _parse_cancel_reasons(d.pop("cancelReasons", UNSET))


        def _parse_online_bell(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        online_bell = _parse_online_bell(d.pop("onlineBell", UNSET))


        stay_desk_dto = cls(
            require_shift=require_shift,
            time_fix_minutes=time_fix_minutes,
            leave_reminder_minutes=leave_reminder_minutes,
            suggest_now=suggest_now,
            cancel_reasons=cancel_reasons,
            online_bell=online_bell,
        )

        return stay_desk_dto

