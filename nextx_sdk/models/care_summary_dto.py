from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CareSummaryDto")



@_attrs_define
class CareSummaryDto:
    

    tasks_due: int | Unset = UNSET
    on_time: int | Unset = UNSET
    late: int | Unset = UNSET
    open_not_due: int | Unset = UNSET
    on_time_rate: float | Unset = UNSET
    appointments: int | Unset = UNSET
    appointments_completed: int | Unset = UNSET
    no_show: int | Unset = UNSET
    cancelled: int | Unset = UNSET
    """ Số đã huỷ """
    attend_rate: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        tasks_due = self.tasks_due

        on_time = self.on_time

        late = self.late

        open_not_due = self.open_not_due

        on_time_rate = self.on_time_rate

        appointments = self.appointments

        appointments_completed = self.appointments_completed

        no_show = self.no_show

        cancelled = self.cancelled

        attend_rate = self.attend_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if tasks_due is not UNSET:
            field_dict["tasksDue"] = tasks_due
        if on_time is not UNSET:
            field_dict["onTime"] = on_time
        if late is not UNSET:
            field_dict["late"] = late
        if open_not_due is not UNSET:
            field_dict["openNotDue"] = open_not_due
        if on_time_rate is not UNSET:
            field_dict["onTimeRate"] = on_time_rate
        if appointments is not UNSET:
            field_dict["appointments"] = appointments
        if appointments_completed is not UNSET:
            field_dict["appointmentsCompleted"] = appointments_completed
        if no_show is not UNSET:
            field_dict["noShow"] = no_show
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled
        if attend_rate is not UNSET:
            field_dict["attendRate"] = attend_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tasks_due = d.pop("tasksDue", UNSET)

        on_time = d.pop("onTime", UNSET)

        late = d.pop("late", UNSET)

        open_not_due = d.pop("openNotDue", UNSET)

        on_time_rate = d.pop("onTimeRate", UNSET)

        appointments = d.pop("appointments", UNSET)

        appointments_completed = d.pop("appointmentsCompleted", UNSET)

        no_show = d.pop("noShow", UNSET)

        cancelled = d.pop("cancelled", UNSET)

        attend_rate = d.pop("attendRate", UNSET)

        care_summary_dto = cls(
            tasks_due=tasks_due,
            on_time=on_time,
            late=late,
            open_not_due=open_not_due,
            on_time_rate=on_time_rate,
            appointments=appointments,
            appointments_completed=appointments_completed,
            no_show=no_show,
            cancelled=cancelled,
            attend_rate=attend_rate,
        )

        return care_summary_dto

