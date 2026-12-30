from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.attendance_summary_item_dto import AttendanceSummaryItemDto





T = TypeVar("T", bound="AttendanceSummaryMonthDto")



@_attrs_define
class AttendanceSummaryMonthDto:
    

    year: int | Unset = UNSET
    """ Năm """
    month: int | Unset = UNSET
    """ Tháng, 1 đến 12 """
    standard_workdays: int | Unset = UNSET
    """ Số công chuẩn """
    standard_work_hours: int | Unset = UNSET
    """ Số giờ công chuẩn """
    items: list[AttendanceSummaryItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    page_number: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    setup_status: None | str | Unset = UNSET
    """ Trạng thái thiết lập """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attendance_summary_item_dto import AttendanceSummaryItemDto # noqa: PLC0415
        year = self.year

        month = self.month

        standard_workdays = self.standard_workdays

        standard_work_hours = self.standard_work_hours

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

        page_number = self.page_number

        page_size = self.page_size

        total_count = self.total_count

        setup_status: None | str | Unset
        if isinstance(self.setup_status, Unset):
            setup_status = UNSET
        else:
            setup_status = self.setup_status


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if standard_workdays is not UNSET:
            field_dict["standardWorkdays"] = standard_workdays
        if standard_work_hours is not UNSET:
            field_dict["standardWorkHours"] = standard_work_hours
        if items is not UNSET:
            field_dict["items"] = items
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if setup_status is not UNSET:
            field_dict["setupStatus"] = setup_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attendance_summary_item_dto import AttendanceSummaryItemDto # noqa: PLC0415
        d = dict(src_dict)
        year = d.pop("year", UNSET)

        month = d.pop("month", UNSET)

        standard_workdays = d.pop("standardWorkdays", UNSET)

        standard_work_hours = d.pop("standardWorkHours", UNSET)

        def _parse_items(data: object) -> list[AttendanceSummaryItemDto] | None | Unset:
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
                    items_type_0_item = AttendanceSummaryItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AttendanceSummaryItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        page_number = d.pop("pageNumber", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_count = d.pop("totalCount", UNSET)

        def _parse_setup_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_status = _parse_setup_status(d.pop("setupStatus", UNSET))


        attendance_summary_month_dto = cls(
            year=year,
            month=month,
            standard_workdays=standard_workdays,
            standard_work_hours=standard_work_hours,
            items=items,
            page_number=page_number,
            page_size=page_size,
            total_count=total_count,
            setup_status=setup_status,
        )

        return attendance_summary_month_dto

