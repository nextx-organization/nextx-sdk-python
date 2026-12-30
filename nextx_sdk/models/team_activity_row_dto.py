from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="TeamActivityRowDto")



@_attrs_define
class TeamActivityRowDto:
    

    staff_id: UUID | Unset = UNSET
    """ Id nhân viên """
    contacts_touched: int | Unset = UNSET
    messages: int | Unset = UNSET
    calls: int | Unset = UNSET
    notes: int | Unset = UNSET
    """ Ghi chú """
    tasks_done: int | Unset = UNSET
    appointments: int | Unset = UNSET
    paying_customers: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        staff_id: str | Unset = UNSET
        if not isinstance(self.staff_id, Unset):
            staff_id = str(self.staff_id)

        contacts_touched = self.contacts_touched

        messages = self.messages

        calls = self.calls

        notes = self.notes

        tasks_done = self.tasks_done

        appointments = self.appointments

        paying_customers = self.paying_customers


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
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
        if paying_customers is not UNSET:
            field_dict["payingCustomers"] = paying_customers

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _staff_id = d.pop("staffId", UNSET)
        staff_id: UUID | Unset
        if isinstance(_staff_id,  Unset):
            staff_id = UNSET
        else:
            staff_id = UUID(_staff_id)




        contacts_touched = d.pop("contactsTouched", UNSET)

        messages = d.pop("messages", UNSET)

        calls = d.pop("calls", UNSET)

        notes = d.pop("notes", UNSET)

        tasks_done = d.pop("tasksDone", UNSET)

        appointments = d.pop("appointments", UNSET)

        paying_customers = d.pop("payingCustomers", UNSET)

        team_activity_row_dto = cls(
            staff_id=staff_id,
            contacts_touched=contacts_touched,
            messages=messages,
            calls=calls,
            notes=notes,
            tasks_done=tasks_done,
            appointments=appointments,
            paying_customers=paying_customers,
        )

        return team_activity_row_dto

