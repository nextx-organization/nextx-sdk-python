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






T = TypeVar("T", bound="CalendarScheduleDto")



@_attrs_define
class CalendarScheduleDto:
    

    id: UUID
    """ Id bản ghi """
    gym_class_id: UUID
    """ Id lớp tập """
    class_name: None | str
    """ Tên lớp """
    category_name: None | str
    """ Tên danh mục """
    category_color: None | str
    """ Màu của nhóm """
    schedule_date: datetime.date
    """ Ngày của lớp """
    start_time: str
    """ Giờ bắt đầu """
    end_time: str
    """ Giờ kết thúc """
    max_capacity: int
    """ Số chỗ tối đa """
    current_bookings: int
    """ Số đã đặt """
    available_slots: int
    """ Số chỗ còn trống """
    status: None | str
    """ Trạng thái """
    is_overflow: bool
    """ Là buổi mở thêm chỗ """
    pending_overflow_requests: int
    seat_mode: None | str
    """ Cách chọn chỗ """
    overflow_bookings: int
    """ Số đặt ở chỗ thêm """
    overflow_capacity: int
    """ Số chỗ thêm """
    waitlist_held_seats: int
    """ Số chỗ đang giữ cho người chờ """
    instructor_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    overflow_source_schedule_id: None | Unset | UUID = UNSET
    overflow_label: None | str | Unset = UNSET
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    instructor_user_id: None | Unset | UUID = UNSET
    """ Id tài khoản huấn luyện viên """
    instructor_display_name: None | str | Unset = UNSET
    """ Tên hiển thị của huấn luyện viên """
    room_id: None | Unset | UUID = UNSET
    """ Id phòng """
    room_name: None | str | Unset = UNSET
    """ Tên phòng """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        gym_class_id = str(self.gym_class_id)

        class_name: None | str
        class_name = self.class_name

        category_name: None | str
        category_name = self.category_name

        category_color: None | str
        category_color = self.category_color

        schedule_date = self.schedule_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        max_capacity = self.max_capacity

        current_bookings = self.current_bookings

        available_slots = self.available_slots

        status: None | str
        status = self.status

        is_overflow = self.is_overflow

        pending_overflow_requests = self.pending_overflow_requests

        seat_mode: None | str
        seat_mode = self.seat_mode

        overflow_bookings = self.overflow_bookings

        overflow_capacity = self.overflow_capacity

        waitlist_held_seats = self.waitlist_held_seats

        instructor_name: None | str | Unset
        if isinstance(self.instructor_name, Unset):
            instructor_name = UNSET
        else:
            instructor_name = self.instructor_name

        overflow_source_schedule_id: None | str | Unset
        if isinstance(self.overflow_source_schedule_id, Unset):
            overflow_source_schedule_id = UNSET
        elif isinstance(self.overflow_source_schedule_id, UUID):
            overflow_source_schedule_id = str(self.overflow_source_schedule_id)
        else:
            overflow_source_schedule_id = self.overflow_source_schedule_id

        overflow_label: None | str | Unset
        if isinstance(self.overflow_label, Unset):
            overflow_label = UNSET
        else:
            overflow_label = self.overflow_label

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        instructor_user_id: None | str | Unset
        if isinstance(self.instructor_user_id, Unset):
            instructor_user_id = UNSET
        elif isinstance(self.instructor_user_id, UUID):
            instructor_user_id = str(self.instructor_user_id)
        else:
            instructor_user_id = self.instructor_user_id

        instructor_display_name: None | str | Unset
        if isinstance(self.instructor_display_name, Unset):
            instructor_display_name = UNSET
        else:
            instructor_display_name = self.instructor_display_name

        room_id: None | str | Unset
        if isinstance(self.room_id, Unset):
            room_id = UNSET
        elif isinstance(self.room_id, UUID):
            room_id = str(self.room_id)
        else:
            room_id = self.room_id

        room_name: None | str | Unset
        if isinstance(self.room_name, Unset):
            room_name = UNSET
        else:
            room_name = self.room_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "gymClassId": gym_class_id,
            "className": class_name,
            "categoryName": category_name,
            "categoryColor": category_color,
            "scheduleDate": schedule_date,
            "startTime": start_time,
            "endTime": end_time,
            "maxCapacity": max_capacity,
            "currentBookings": current_bookings,
            "availableSlots": available_slots,
            "status": status,
            "isOverflow": is_overflow,
            "pendingOverflowRequests": pending_overflow_requests,
            "seatMode": seat_mode,
            "overflowBookings": overflow_bookings,
            "overflowCapacity": overflow_capacity,
            "waitlistHeldSeats": waitlist_held_seats,
        })
        if instructor_name is not UNSET:
            field_dict["instructorName"] = instructor_name
        if overflow_source_schedule_id is not UNSET:
            field_dict["overflowSourceScheduleId"] = overflow_source_schedule_id
        if overflow_label is not UNSET:
            field_dict["overflowLabel"] = overflow_label
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if instructor_user_id is not UNSET:
            field_dict["instructorUserId"] = instructor_user_id
        if instructor_display_name is not UNSET:
            field_dict["instructorDisplayName"] = instructor_display_name
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if room_name is not UNSET:
            field_dict["roomName"] = room_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        gym_class_id = UUID(d.pop("gymClassId"))




        def _parse_class_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        class_name = _parse_class_name(d.pop("className"))


        def _parse_category_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category_name = _parse_category_name(d.pop("categoryName"))


        def _parse_category_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category_color = _parse_category_color(d.pop("categoryColor"))


        schedule_date = datetime.date.fromisoformat(d.pop("scheduleDate"))




        start_time = d.pop("startTime")

        end_time = d.pop("endTime")

        max_capacity = d.pop("maxCapacity")

        current_bookings = d.pop("currentBookings")

        available_slots = d.pop("availableSlots")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        is_overflow = d.pop("isOverflow")

        pending_overflow_requests = d.pop("pendingOverflowRequests")

        def _parse_seat_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        seat_mode = _parse_seat_mode(d.pop("seatMode"))


        overflow_bookings = d.pop("overflowBookings")

        overflow_capacity = d.pop("overflowCapacity")

        waitlist_held_seats = d.pop("waitlistHeldSeats")

        def _parse_instructor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_name = _parse_instructor_name(d.pop("instructorName", UNSET))


        def _parse_overflow_source_schedule_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                overflow_source_schedule_id_type_0 = UUID(data)



                return overflow_source_schedule_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        overflow_source_schedule_id = _parse_overflow_source_schedule_id(d.pop("overflowSourceScheduleId", UNSET))


        def _parse_overflow_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overflow_label = _parse_overflow_label(d.pop("overflowLabel", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_instructor_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                instructor_user_id_type_0 = UUID(data)



                return instructor_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        instructor_user_id = _parse_instructor_user_id(d.pop("instructorUserId", UNSET))


        def _parse_instructor_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_display_name = _parse_instructor_display_name(d.pop("instructorDisplayName", UNSET))


        def _parse_room_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                room_id_type_0 = UUID(data)



                return room_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        room_id = _parse_room_id(d.pop("roomId", UNSET))


        def _parse_room_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        room_name = _parse_room_name(d.pop("roomName", UNSET))


        calendar_schedule_dto = cls(
            id=id,
            gym_class_id=gym_class_id,
            class_name=class_name,
            category_name=category_name,
            category_color=category_color,
            schedule_date=schedule_date,
            start_time=start_time,
            end_time=end_time,
            max_capacity=max_capacity,
            current_bookings=current_bookings,
            available_slots=available_slots,
            status=status,
            is_overflow=is_overflow,
            pending_overflow_requests=pending_overflow_requests,
            seat_mode=seat_mode,
            overflow_bookings=overflow_bookings,
            overflow_capacity=overflow_capacity,
            waitlist_held_seats=waitlist_held_seats,
            instructor_name=instructor_name,
            overflow_source_schedule_id=overflow_source_schedule_id,
            overflow_label=overflow_label,
            branch_id=branch_id,
            branch_name=branch_name,
            instructor_user_id=instructor_user_id,
            instructor_display_name=instructor_display_name,
            room_id=room_id,
            room_name=room_name,
        )

        return calendar_schedule_dto

