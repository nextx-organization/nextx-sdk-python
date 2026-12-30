from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.calendar_holiday import CalendarHoliday
  from ..models.calendar_shift import CalendarShift





T = TypeVar("T", bound="CalendarRequest")



@_attrs_define
class CalendarRequest:
    

    name: None | str
    """ Tên """
    shifts: list[CalendarShift] | None
    """ Các ca """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    holidays: list[CalendarHoliday] | None | Unset = UNSET
    """ Các ngày nghỉ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.calendar_holiday import CalendarHoliday # noqa: PLC0415
        from ..models.calendar_shift import CalendarShift # noqa: PLC0415
        name: None | str
        name = self.name

        shifts: list[dict[str, Any]] | None
        if isinstance(self.shifts, list):
            shifts = []
            for shifts_type_0_item_data in self.shifts:
                shifts_type_0_item = shifts_type_0_item_data.to_dict()
                shifts.append(shifts_type_0_item)


        else:
            shifts = self.shifts

        is_default = self.is_default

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "shifts": shifts,
        })
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if holidays is not UNSET:
            field_dict["holidays"] = holidays

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.calendar_holiday import CalendarHoliday # noqa: PLC0415
        from ..models.calendar_shift import CalendarShift # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_shifts(data: object) -> list[CalendarShift] | None:
            if data is None:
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
            return cast(list[CalendarShift] | None, data)

        shifts = _parse_shifts(d.pop("shifts"))


        is_default = d.pop("isDefault", UNSET)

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


        calendar_request = cls(
            name=name,
            shifts=shifts,
            is_default=is_default,
            holidays=holidays,
        )

        return calendar_request

