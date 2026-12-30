from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.calendar_holiday import CalendarHoliday
  from ..models.calendar_shift import CalendarShift





T = TypeVar("T", bound="MrpCalendarDto")



@_attrs_define
class MrpCalendarDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    shifts: list[CalendarShift] | None | Unset = UNSET
    """ Các ca """
    holidays: list[CalendarHoliday] | None | Unset = UNSET
    """ Các ngày nghỉ """
    average_day_minutes: float | Unset = UNSET
    """ Số phút làm việc trung bình mỗi ngày """





    def to_dict(self) -> dict[str, Any]:
        from ..models.calendar_holiday import CalendarHoliday # noqa: PLC0415
        from ..models.calendar_shift import CalendarShift # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        is_default = self.is_default

        shifts: list[dict[str, Any]] | None | Unset
        if isinstance(self.shifts, Unset):
            shifts = UNSET
        elif isinstance(self.shifts, list):
            shifts = []
            for shifts_type_0_item_data in self.shifts:
                shifts_type_0_item = shifts_type_0_item_data.to_dict()
                shifts.append(shifts_type_0_item)


        else:
            shifts = self.shifts

        holidays: list[dict[str, Any]] | None | Unset
        if isinstance(self.holidays, Unset):
            holidays = UNSET
        elif isinstance(self.holidays, list):
            holidays = []
            for holidays_type_0_item_data in self.holidays:
                holidays_type_0_item = holidays_type_0_item_data.to_dict()
                holidays.append(holidays_type_0_item)


        else:
            holidays = self.holidays

        average_day_minutes = self.average_day_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if shifts is not UNSET:
            field_dict["shifts"] = shifts
        if holidays is not UNSET:
            field_dict["holidays"] = holidays
        if average_day_minutes is not UNSET:
            field_dict["averageDayMinutes"] = average_day_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.calendar_holiday import CalendarHoliday # noqa: PLC0415
        from ..models.calendar_shift import CalendarShift # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        is_default = d.pop("isDefault", UNSET)

        def _parse_shifts(data: object) -> list[CalendarShift] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shifts_type_0 = []
                _shifts_type_0 = data
                for shifts_type_0_item_data in (_shifts_type_0):
                    shifts_type_0_item = CalendarShift.from_dict(shifts_type_0_item_data)



                    shifts_type_0.append(shifts_type_0_item)

                return shifts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CalendarShift] | None | Unset, data)

        shifts = _parse_shifts(d.pop("shifts", UNSET))


        def _parse_holidays(data: object) -> list[CalendarHoliday] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                holidays_type_0 = []
                _holidays_type_0 = data
                for holidays_type_0_item_data in (_holidays_type_0):
                    holidays_type_0_item = CalendarHoliday.from_dict(holidays_type_0_item_data)



                    holidays_type_0.append(holidays_type_0_item)

                return holidays_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CalendarHoliday] | None | Unset, data)

        holidays = _parse_holidays(d.pop("holidays", UNSET))


        average_day_minutes = d.pop("averageDayMinutes", UNSET)

        mrp_calendar_dto = cls(
            id=id,
            name=name,
            is_default=is_default,
            shifts=shifts,
            holidays=holidays,
            average_day_minutes=average_day_minutes,
        )

        return mrp_calendar_dto

