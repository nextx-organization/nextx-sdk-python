from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CareStaffRowDto")



@_attrs_define
class CareStaffRowDto:
    

    staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    due: int | Unset = UNSET
    """ Bạn được đổi hạn """
    on_time: int | Unset = UNSET
    late: int | Unset = UNSET
    appointments: int | Unset = UNSET
    no_show: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        staff_id: None | str | Unset
        if isinstance(self.staff_id, Unset):
            staff_id = UNSET
        elif isinstance(self.staff_id, UUID):
            staff_id = str(self.staff_id)
        else:
            staff_id = self.staff_id

        due = self.due

        on_time = self.on_time

        late = self.late

        appointments = self.appointments

        no_show = self.no_show


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
        if due is not UNSET:
            field_dict["due"] = due
        if on_time is not UNSET:
            field_dict["onTime"] = on_time
        if late is not UNSET:
            field_dict["late"] = late
        if appointments is not UNSET:
            field_dict["appointments"] = appointments
        if no_show is not UNSET:
            field_dict["noShow"] = no_show

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_staff_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                staff_id_type_0 = UUID(data)



                return staff_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        staff_id = _parse_staff_id(d.pop("staffId", UNSET))


        due = d.pop("due", UNSET)

        on_time = d.pop("onTime", UNSET)

        late = d.pop("late", UNSET)

        appointments = d.pop("appointments", UNSET)

        no_show = d.pop("noShow", UNSET)

        care_staff_row_dto = cls(
            staff_id=staff_id,
            due=due,
            on_time=on_time,
            late=late,
            appointments=appointments,
            no_show=no_show,
        )

        return care_staff_row_dto

