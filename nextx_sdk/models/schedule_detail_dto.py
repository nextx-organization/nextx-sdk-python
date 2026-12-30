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

if TYPE_CHECKING:
  from ..models.class_booking_dto import ClassBookingDto
  from ..models.class_instructor_dto import ClassInstructorDto





T = TypeVar("T", bound="ScheduleDetailDto")



@_attrs_define
class ScheduleDetailDto:
    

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
    duration_minutes: int
    """ Thời lượng, phút """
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
    bookings: list[ClassBookingDto] | None
    """ Các lượt đặt """
    class_qr_enabled: bool
    """ Điểm danh bằng mã QR của lớp """
    has_custom_assistants: bool
    seat_mode: None | str
    """ Cách chọn chỗ """
    overflow_bookings: int
    """ Số đặt ở chỗ thêm """
    overflow_capacity: int
    """ Số chỗ thêm """
    waitlist_held_seats: int
    """ Số chỗ đang giữ cho người chờ """
    instructor_user_id: None | Unset | UUID = UNSET
    """ Id tài khoản huấn luyện viên """
    instructor_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    overflow_source_schedule_id: None | Unset | UUID = UNSET
    overflow_label: None | str | Unset = UNSET
    attendance_closed_at: datetime.datetime | None | Unset = UNSET
    """ Chốt điểm danh lúc """
    attendance_closed_by_name: None | str | Unset = UNSET
    """ Người chốt điểm danh """
    scan_window_opens_at: datetime.datetime | None | Unset = UNSET
    """ Nhận quét từ """
    scan_window_closes_at: datetime.datetime | None | Unset = UNSET
    """ Ngừng nhận quét lúc """
    auto_close_at: datetime.datetime | None | Unset = UNSET
    """ Tự đóng lúc """
    instructor_display_name: None | str | Unset = UNSET
    """ Tên hiển thị của huấn luyện viên """
    assistant_instructors: list[ClassInstructorDto] | None | Unset = UNSET
    """ Các huấn luyện viên phụ """
    room_id: None | Unset | UUID = UNSET
    """ Id phòng """
    room_name: None | str | Unset = UNSET
    """ Tên phòng """
    room_layout_id: None | Unset | UUID = UNSET
    """ Id sơ đồ phòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.class_booking_dto import ClassBookingDto # noqa: PLC0415
        from ..models.class_instructor_dto import ClassInstructorDto # noqa: PLC0415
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

        duration_minutes = self.duration_minutes

        max_capacity = self.max_capacity

        current_bookings = self.current_bookings

        available_slots = self.available_slots

        status: None | str
        status = self.status

        is_overflow = self.is_overflow

        pending_overflow_requests = self.pending_overflow_requests

        bookings: list[dict[str, Any]] | None
        if isinstance(self.bookings, list):
            bookings = []
            for bookings_type_0_item_data in self.bookings:
                bookings_type_0_item = bookings_type_0_item_data.to_dict()
                bookings.append(bookings_type_0_item)


        else:
            bookings = self.bookings

        class_qr_enabled = self.class_qr_enabled

        has_custom_assistants = self.has_custom_assistants

        seat_mode: None | str
        seat_mode = self.seat_mode

        overflow_bookings = self.overflow_bookings

        overflow_capacity = self.overflow_capacity

        waitlist_held_seats = self.waitlist_held_seats

        instructor_user_id: None | str | Unset
        if isinstance(self.instructor_user_id, Unset):
            instructor_user_id = UNSET
        elif isinstance(self.instructor_user_id, UUID):
            instructor_user_id = str(self.instructor_user_id)
        else:
            instructor_user_id = self.instructor_user_id

        instructor_name: None | str | Unset
        if isinstance(self.instructor_name, Unset):
            instructor_name = UNSET
        else:
            instructor_name = self.instructor_name

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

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

        attendance_closed_at: None | str | Unset
        if isinstance(self.attendance_closed_at, Unset):
            attendance_closed_at = UNSET
        elif isinstance(self.attendance_closed_at, datetime.datetime):
            attendance_closed_at = self.attendance_closed_at.isoformat()
        else:
            attendance_closed_at = self.attendance_closed_at

        attendance_closed_by_name: None | str | Unset
        if isinstance(self.attendance_closed_by_name, Unset):
            attendance_closed_by_name = UNSET
        else:
            attendance_closed_by_name = self.attendance_closed_by_name

        scan_window_opens_at: None | str | Unset
        if isinstance(self.scan_window_opens_at, Unset):
            scan_window_opens_at = UNSET
        elif isinstance(self.scan_window_opens_at, datetime.datetime):
            scan_window_opens_at = self.scan_window_opens_at.isoformat()
        else:
            scan_window_opens_at = self.scan_window_opens_at

        scan_window_closes_at: None | str | Unset
        if isinstance(self.scan_window_closes_at, Unset):
            scan_window_closes_at = UNSET
        elif isinstance(self.scan_window_closes_at, datetime.datetime):
            scan_window_closes_at = self.scan_window_closes_at.isoformat()
        else:
            scan_window_closes_at = self.scan_window_closes_at

        auto_close_at: None | str | Unset
        if isinstance(self.auto_close_at, Unset):
            auto_close_at = UNSET
        elif isinstance(self.auto_close_at, datetime.datetime):
            auto_close_at = self.auto_close_at.isoformat()
        else:
            auto_close_at = self.auto_close_at

        instructor_display_name: None | str | Unset
        if isinstance(self.instructor_display_name, Unset):
            instructor_display_name = UNSET
        else:
            instructor_display_name = self.instructor_display_name

        assistant_instructors: list[dict[str, Any]] | None | Unset
        if isinstance(self.assistant_instructors, Unset):
            assistant_instructors = UNSET
        elif isinstance(self.assistant_instructors, list):
            assistant_instructors = []
            for assistant_instructors_type_0_item_data in self.assistant_instructors:
                assistant_instructors_type_0_item = assistant_instructors_type_0_item_data.to_dict()
                assistant_instructors.append(assistant_instructors_type_0_item)


        else:
            assistant_instructors = self.assistant_instructors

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

        room_layout_id: None | str | Unset
        if isinstance(self.room_layout_id, Unset):
            room_layout_id = UNSET
        elif isinstance(self.room_layout_id, UUID):
            room_layout_id = str(self.room_layout_id)
        else:
            room_layout_id = self.room_layout_id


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
            "durationMinutes": duration_minutes,
            "maxCapacity": max_capacity,
            "currentBookings": current_bookings,
            "availableSlots": available_slots,
            "status": status,
            "isOverflow": is_overflow,
            "pendingOverflowRequests": pending_overflow_requests,
            "bookings": bookings,
            "classQrEnabled": class_qr_enabled,
            "hasCustomAssistants": has_custom_assistants,
            "seatMode": seat_mode,
            "overflowBookings": overflow_bookings,
            "overflowCapacity": overflow_capacity,
            "waitlistHeldSeats": waitlist_held_seats,
        })
        if instructor_user_id is not UNSET:
            field_dict["instructorUserId"] = instructor_user_id
        if instructor_name is not UNSET:
            field_dict["instructorName"] = instructor_name
        if notes is not UNSET:
            field_dict["notes"] = notes
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if overflow_source_schedule_id is not UNSET:
            field_dict["overflowSourceScheduleId"] = overflow_source_schedule_id
        if overflow_label is not UNSET:
            field_dict["overflowLabel"] = overflow_label
        if attendance_closed_at is not UNSET:
            field_dict["attendanceClosedAt"] = attendance_closed_at
        if attendance_closed_by_name is not UNSET:
            field_dict["attendanceClosedByName"] = attendance_closed_by_name
        if scan_window_opens_at is not UNSET:
            field_dict["scanWindowOpensAt"] = scan_window_opens_at
        if scan_window_closes_at is not UNSET:
            field_dict["scanWindowClosesAt"] = scan_window_closes_at
        if auto_close_at is not UNSET:
            field_dict["autoCloseAt"] = auto_close_at
        if instructor_display_name is not UNSET:
            field_dict["instructorDisplayName"] = instructor_display_name
        if assistant_instructors is not UNSET:
            field_dict["assistantInstructors"] = assistant_instructors
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if room_name is not UNSET:
            field_dict["roomName"] = room_name
        if room_layout_id is not UNSET:
            field_dict["roomLayoutId"] = room_layout_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.class_booking_dto import ClassBookingDto # noqa: PLC0415
        from ..models.class_instructor_dto import ClassInstructorDto # noqa: PLC0415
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

        duration_minutes = d.pop("durationMinutes")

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

        def _parse_bookings(data: object) -> list[ClassBookingDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bookings_type_0 = []
                _bookings_type_0 = data
                for bookings_type_0_item_data in (_bookings_type_0):
                    bookings_type_0_item = ClassBookingDto.from_dict(bookings_type_0_item_data)



                    bookings_type_0.append(bookings_type_0_item)

                return bookings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClassBookingDto] | None, data)

        bookings = _parse_bookings(d.pop("bookings"))


        class_qr_enabled = d.pop("classQrEnabled")

        has_custom_assistants = d.pop("hasCustomAssistants")

        def _parse_seat_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        seat_mode = _parse_seat_mode(d.pop("seatMode"))


        overflow_bookings = d.pop("overflowBookings")

        overflow_capacity = d.pop("overflowCapacity")

        waitlist_held_seats = d.pop("waitlistHeldSeats")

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


        def _parse_instructor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_name = _parse_instructor_name(d.pop("instructorName", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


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


        def _parse_attendance_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                attendance_closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return attendance_closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        attendance_closed_at = _parse_attendance_closed_at(d.pop("attendanceClosedAt", UNSET))


        def _parse_attendance_closed_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attendance_closed_by_name = _parse_attendance_closed_by_name(d.pop("attendanceClosedByName", UNSET))


        def _parse_scan_window_opens_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scan_window_opens_at_type_0 = datetime.datetime.fromisoformat(data)



                return scan_window_opens_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scan_window_opens_at = _parse_scan_window_opens_at(d.pop("scanWindowOpensAt", UNSET))


        def _parse_scan_window_closes_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scan_window_closes_at_type_0 = datetime.datetime.fromisoformat(data)



                return scan_window_closes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scan_window_closes_at = _parse_scan_window_closes_at(d.pop("scanWindowClosesAt", UNSET))


        def _parse_auto_close_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auto_close_at_type_0 = datetime.datetime.fromisoformat(data)



                return auto_close_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        auto_close_at = _parse_auto_close_at(d.pop("autoCloseAt", UNSET))


        def _parse_instructor_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_display_name = _parse_instructor_display_name(d.pop("instructorDisplayName", UNSET))


        def _parse_assistant_instructors(data: object) -> list[ClassInstructorDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assistant_instructors_type_0 = []
                _assistant_instructors_type_0 = data
                for assistant_instructors_type_0_item_data in (_assistant_instructors_type_0):
                    assistant_instructors_type_0_item = ClassInstructorDto.from_dict(assistant_instructors_type_0_item_data)



                    assistant_instructors_type_0.append(assistant_instructors_type_0_item)

                return assistant_instructors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClassInstructorDto] | None | Unset, data)

        assistant_instructors = _parse_assistant_instructors(d.pop("assistantInstructors", UNSET))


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


        def _parse_room_layout_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                room_layout_id_type_0 = UUID(data)



                return room_layout_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        room_layout_id = _parse_room_layout_id(d.pop("roomLayoutId", UNSET))


        schedule_detail_dto = cls(
            id=id,
            gym_class_id=gym_class_id,
            class_name=class_name,
            category_name=category_name,
            category_color=category_color,
            schedule_date=schedule_date,
            start_time=start_time,
            end_time=end_time,
            duration_minutes=duration_minutes,
            max_capacity=max_capacity,
            current_bookings=current_bookings,
            available_slots=available_slots,
            status=status,
            is_overflow=is_overflow,
            pending_overflow_requests=pending_overflow_requests,
            bookings=bookings,
            class_qr_enabled=class_qr_enabled,
            has_custom_assistants=has_custom_assistants,
            seat_mode=seat_mode,
            overflow_bookings=overflow_bookings,
            overflow_capacity=overflow_capacity,
            waitlist_held_seats=waitlist_held_seats,
            instructor_user_id=instructor_user_id,
            instructor_name=instructor_name,
            notes=notes,
            cancel_reason=cancel_reason,
            overflow_source_schedule_id=overflow_source_schedule_id,
            overflow_label=overflow_label,
            attendance_closed_at=attendance_closed_at,
            attendance_closed_by_name=attendance_closed_by_name,
            scan_window_opens_at=scan_window_opens_at,
            scan_window_closes_at=scan_window_closes_at,
            auto_close_at=auto_close_at,
            instructor_display_name=instructor_display_name,
            assistant_instructors=assistant_instructors,
            room_id=room_id,
            room_name=room_name,
            room_layout_id=room_layout_id,
        )

        return schedule_detail_dto

