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
  from ..models.timesheet_day_dto import TimesheetDayDto
  from ..models.timesheet_totals_dto import TimesheetTotalsDto





T = TypeVar("T", bound="TimesheetStaffRowDto")



@_attrs_define
class TimesheetStaffRowDto:
    

    staff_profile_id: UUID
    """ Id nhân viên phòng tập """
    staff_code: None | str
    """ Mã nhân viên """
    staff_name: None | str
    """ Tên nhân viên """
    days: list[TimesheetDayDto] | None
    """ Công từng ngày """
    totals: TimesheetTotalsDto
    position_name: None | str | Unset = UNSET
    """ Tên chức vụ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.timesheet_day_dto import TimesheetDayDto # noqa: PLC0415
        from ..models.timesheet_totals_dto import TimesheetTotalsDto # noqa: PLC0415
        staff_profile_id = str(self.staff_profile_id)

        staff_code: None | str
        staff_code = self.staff_code

        staff_name: None | str
        staff_name = self.staff_name

        days: list[dict[str, Any]] | None
        if isinstance(self.days, list):
            days = []
            for days_type_0_item_data in self.days:
                days_type_0_item = days_type_0_item_data.to_dict()
                days.append(days_type_0_item)


        else:
            days = self.days

        totals = self.totals.to_dict()

        position_name: None | str | Unset
        if isinstance(self.position_name, Unset):
            position_name = UNSET
        else:
            position_name = self.position_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "staffProfileId": staff_profile_id,
            "staffCode": staff_code,
            "staffName": staff_name,
            "days": days,
            "totals": totals,
        })
        if position_name is not UNSET:
            field_dict["positionName"] = position_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.timesheet_day_dto import TimesheetDayDto # noqa: PLC0415
        from ..models.timesheet_totals_dto import TimesheetTotalsDto # noqa: PLC0415
        d = dict(src_dict)
        staff_profile_id = UUID(d.pop("staffProfileId"))




        def _parse_staff_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        staff_code = _parse_staff_code(d.pop("staffCode"))


        def _parse_staff_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        staff_name = _parse_staff_name(d.pop("staffName"))


        def _parse_days(data: object) -> list[TimesheetDayDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = []
                _days_type_0 = data
                for days_type_0_item_data in (_days_type_0):
                    days_type_0_item = TimesheetDayDto.from_dict(days_type_0_item_data)



                    days_type_0.append(days_type_0_item)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TimesheetDayDto] | None, data)

        days = _parse_days(d.pop("days"))


        totals = TimesheetTotalsDto.from_dict(d.pop("totals"))




        def _parse_position_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        position_name = _parse_position_name(d.pop("positionName", UNSET))


        timesheet_staff_row_dto = cls(
            staff_profile_id=staff_profile_id,
            staff_code=staff_code,
            staff_name=staff_name,
            days=days,
            totals=totals,
            position_name=position_name,
        )

        return timesheet_staff_row_dto

