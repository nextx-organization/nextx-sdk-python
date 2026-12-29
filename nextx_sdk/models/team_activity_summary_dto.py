from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TeamActivitySummaryDto")



@_attrs_define
class TeamActivitySummaryDto:
    

    contacts_touched: int | Unset = UNSET
    messages: int | Unset = UNSET
    calls: int | Unset = UNSET
    notes: int | Unset = UNSET
    """ Ghi chú """
    tasks_done: int | Unset = UNSET
    appointments: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        contacts_touched = self.contacts_touched

        messages = self.messages

        calls = self.calls

        notes = self.notes

        tasks_done = self.tasks_done

        appointments = self.appointments


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contacts_touched is not UNSET:
            field_dict["contactsTouched"] = contacts_touched
        if messages is not UNSET:
            field_dict["messages"] = messages
        if calls is not UNSET:
            field_dict["calls"] = calls
        if notes is not UNSET:
            field_dict["notes"] = notes
        if tasks_done is not UNSET:
            field_dict["tasksDone"] = tasks_done
        if appointments is not UNSET:
            field_dict["appointments"] = appointments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contacts_touched = d.pop("contactsTouched", UNSET)

        messages = d.pop("messages", UNSET)

        calls = d.pop("calls", UNSET)

        notes = d.pop("notes", UNSET)

        tasks_done = d.pop("tasksDone", UNSET)

        appointments = d.pop("appointments", UNSET)

        team_activity_summary_dto = cls(
            contacts_touched=contacts_touched,
            messages=messages,
            calls=calls,
            notes=notes,
            tasks_done=tasks_done,
            appointments=appointments,
        )

        return team_activity_summary_dto

