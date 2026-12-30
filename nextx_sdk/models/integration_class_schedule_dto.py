from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="IntegrationClassScheduleDto")



@_attrs_define
class IntegrationClassScheduleDto:
    

    id: UUID
    """ Id bản ghi """
    class_id: UUID
    """ Id lớp """
    date: datetime.date
    """ Ngày """
    start_time: str
    """ Giờ bắt đầu """
    end_time: str
    """ Giờ kết thúc """
    max_capacity: int
    """ Số chỗ tối đa """
    current_bookings: int
    """ Số đã đặt """
    status: None | str
    """ Trạng thái """
    branch_id: UUID
    """ Id chi nhánh """
    class_name: None | str | Unset = UNSET
    """ Tên lớp """
    instructor_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        class_id = str(self.class_id)

        date = self.date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        max_capacity = self.max_capacity

        current_bookings = self.current_bookings

        status: None | str
        status = self.status

        branch_id = str(self.branch_id)

        class_name: None | str | Unset
        if isinstance(self.class_name, Unset):
            class_name = UNSET
        else:
            class_name = self.class_name

        instructor_name: None | str | Unset
        if isinstance(self.instructor_name, Unset):
            instructor_name = UNSET
        else:
            instructor_name = self.instructor_name

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "classId": class_id,
            "date": date,
            "startTime": start_time,
            "endTime": end_time,
            "maxCapacity": max_capacity,
            "currentBookings": current_bookings,
            "status": status,
            "branchId": branch_id,
        })
        if class_name is not UNSET:
            field_dict["className"] = class_name
        if instructor_name is not UNSET:
            field_dict["instructorName"] = instructor_name
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        class_id = UUID(d.pop("classId"))




        date = datetime.date.fromisoformat(d.pop("date"))




        start_time = d.pop("startTime")

        end_time = d.pop("endTime")

        max_capacity = d.pop("maxCapacity")

        current_bookings = d.pop("currentBookings")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        branch_id = UUID(d.pop("branchId"))




        def _parse_class_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_name = _parse_class_name(d.pop("className", UNSET))


        def _parse_instructor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_name = _parse_instructor_name(d.pop("instructorName", UNSET))


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        integration_class_schedule_dto = cls(
            id=id,
            class_id=class_id,
            date=date,
            start_time=start_time,
            end_time=end_time,
            max_capacity=max_capacity,
            current_bookings=current_bookings,
            status=status,
            branch_id=branch_id,
            class_name=class_name,
            instructor_name=instructor_name,
            branch_code=branch_code,
        )

        return integration_class_schedule_dto

