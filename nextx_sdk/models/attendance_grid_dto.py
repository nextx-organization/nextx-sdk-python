from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.attendance_grid_row_dto import AttendanceGridRowDto
  from ..models.attendance_grid_shift_dto import AttendanceGridShiftDto
  from ..models.attendance_grid_totals_dto import AttendanceGridTotalsDto





T = TypeVar("T", bound="AttendanceGridDto")



@_attrs_define
class AttendanceGridDto:
    

    year: int | Unset = UNSET
    """ Năm """
    month: int | Unset = UNSET
    """ Tháng, 1 đến 12 """
    days_in_month: int | Unset = UNSET
    """ Số ngày trong tháng """
    items: list[AttendanceGridRowDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    shifts: list[AttendanceGridShiftDto] | None | Unset = UNSET
    """ Các ca """
    totals: AttendanceGridTotalsDto | Unset = UNSET
    page_number: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attendance_grid_row_dto import AttendanceGridRowDto # noqa: PLC0415
        from ..models.attendance_grid_shift_dto import AttendanceGridShiftDto # noqa: PLC0415
        from ..models.attendance_grid_totals_dto import AttendanceGridTotalsDto # noqa: PLC0415
        year = self.year

        month = self.month

        days_in_month = self.days_in_month

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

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

        totals: dict[str, Any] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = self.totals.to_dict()

        page_number = self.page_number

        page_size = self.page_size

        total_count = self.total_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if days_in_month is not UNSET:
            field_dict["daysInMonth"] = days_in_month
        if items is not UNSET:
            field_dict["items"] = items
        if shifts is not UNSET:
            field_dict["shifts"] = shifts
        if totals is not UNSET:
            field_dict["totals"] = totals
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attendance_grid_row_dto import AttendanceGridRowDto # noqa: PLC0415
        from ..models.attendance_grid_shift_dto import AttendanceGridShiftDto # noqa: PLC0415
        from ..models.attendance_grid_totals_dto import AttendanceGridTotalsDto # noqa: PLC0415
        d = dict(src_dict)
        year = d.pop("year", UNSET)

        month = d.pop("month", UNSET)

        days_in_month = d.pop("daysInMonth", UNSET)

        def _parse_items(data: object) -> list[AttendanceGridRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = AttendanceGridRowDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AttendanceGridRowDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_shifts(data: object) -> list[AttendanceGridShiftDto] | None | Unset:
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
                    shifts_type_0_item = AttendanceGridShiftDto.from_dict(shifts_type_0_item_data)



                    shifts_type_0.append(shifts_type_0_item)

                return shifts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AttendanceGridShiftDto] | None | Unset, data)

        shifts = _parse_shifts(d.pop("shifts", UNSET))


        _totals = d.pop("totals", UNSET)
        totals: AttendanceGridTotalsDto | Unset
        if isinstance(_totals,  Unset):
            totals = UNSET
        else:
            totals = AttendanceGridTotalsDto.from_dict(_totals)




        page_number = d.pop("pageNumber", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_count = d.pop("totalCount", UNSET)

        attendance_grid_dto = cls(
            year=year,
            month=month,
            days_in_month=days_in_month,
            items=items,
            shifts=shifts,
            totals=totals,
            page_number=page_number,
            page_size=page_size,
            total_count=total_count,
        )

        return attendance_grid_dto

