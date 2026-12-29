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
  from ..models.class_quota_dto import ClassQuotaDto





T = TypeVar("T", bound="ClassBookingDto")



@_attrs_define
class ClassBookingDto:
    

    id: UUID
    """ Id bản ghi """
    class_schedule_id: UUID
    """ Id lịch lớp """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    member_name: None | str
    """ Tên hội viên """
    subscription_id: UUID
    """ Id gói đã đăng ký """
    booking_status: None | str
    """ Trạng thái đặt chỗ """
    booked_at: datetime.datetime
    """ Đặt chỗ lúc """
    penalty_waived: bool
    """ Đã miễn phạt """
    penalty_flags: int
    """ Số cờ phạt """
    is_overflow_seat: bool
    """ Là chỗ thêm """
    companion_count: int
    """ Số người đi cùng """
    deduct_mode: None | str
    """ Cách trừ buổi """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    package_name: None | str | Unset = UNSET
    """ Tên gói """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    penalty_applied: None | str | Unset = UNSET
    """ Hình phạt đã áp """
    penalty_days: int | None | Unset = UNSET
    """ Số ngày bị phạt """
    penalty_sessions: int | None | Unset = UNSET
    """ Số buổi bị phạt """
    booked_by_user_id: None | Unset | UUID = UNSET
    """ Id người đặt """
    class_name: None | str | Unset = UNSET
    """ Tên lớp """
    schedule_date: datetime.date | None | Unset = UNSET
    """ Ngày của lớp """
    start_time: None | str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: None | str | Unset = UNSET
    """ Giờ kết thúc """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng """
    instructor_code: None | str | Unset = UNSET
    """ Mã huấn luyện viên """
    instructor_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    cancel_source: None | str | Unset = UNSET
    """ Huỷ từ đâu """
    quota: list[ClassQuotaDto] | None | Unset = UNSET
    """ Hạn mức """
    attended_at: datetime.datetime | None | Unset = UNSET
    """ Có mặt lúc """
    attended_by_name: None | str | Unset = UNSET
    """ Người điểm danh """
    attendance_method: None | str | Unset = UNSET
    """ Cách điểm danh """
    seat_no: int | None | Unset = UNSET
    """ Số ghế """
    seat_type_id: None | Unset | UUID = UNSET
    """ Id loại ghế """





    def to_dict(self) -> dict[str, Any]:
        from ..models.class_quota_dto import ClassQuotaDto # noqa: PLC0415
        id = str(self.id)

        class_schedule_id = str(self.class_schedule_id)

        gym_profile_id = str(self.gym_profile_id)

        member_name: None | str
        member_name = self.member_name

        subscription_id = str(self.subscription_id)

        booking_status: None | str
        booking_status = self.booking_status

        booked_at = self.booked_at.isoformat()

        penalty_waived = self.penalty_waived

        penalty_flags = self.penalty_flags

        is_overflow_seat = self.is_overflow_seat

        companion_count = self.companion_count

        deduct_mode: None | str
        deduct_mode = self.deduct_mode

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        package_name: None | str | Unset
        if isinstance(self.package_name, Unset):
            package_name = UNSET
        else:
            package_name = self.package_name

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        penalty_applied: None | str | Unset
        if isinstance(self.penalty_applied, Unset):
            penalty_applied = UNSET
        else:
            penalty_applied = self.penalty_applied

        penalty_days: int | None | Unset
        if isinstance(self.penalty_days, Unset):
            penalty_days = UNSET
        else:
            penalty_days = self.penalty_days

        penalty_sessions: int | None | Unset
        if isinstance(self.penalty_sessions, Unset):
            penalty_sessions = UNSET
        else:
            penalty_sessions = self.penalty_sessions

        booked_by_user_id: None | str | Unset
        if isinstance(self.booked_by_user_id, Unset):
            booked_by_user_id = UNSET
        elif isinstance(self.booked_by_user_id, UUID):
            booked_by_user_id = str(self.booked_by_user_id)
        else:
            booked_by_user_id = self.booked_by_user_id

        class_name: None | str | Unset
        if isinstance(self.class_name, Unset):
            class_name = UNSET
        else:
            class_name = self.class_name

        schedule_date: None | str | Unset
        if isinstance(self.schedule_date, Unset):
            schedule_date = UNSET
        elif isinstance(self.schedule_date, datetime.date):
            schedule_date = self.schedule_date.isoformat()
        else:
            schedule_date = self.schedule_date

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        contract_code: None | str | Unset
        if isinstance(self.contract_code, Unset):
            contract_code = UNSET
        else:
            contract_code = self.contract_code

        instructor_code: None | str | Unset
        if isinstance(self.instructor_code, Unset):
            instructor_code = UNSET
        else:
            instructor_code = self.instructor_code

        instructor_name: None | str | Unset
        if isinstance(self.instructor_name, Unset):
            instructor_name = UNSET
        else:
            instructor_name = self.instructor_name

        cancel_source: None | str | Unset
        if isinstance(self.cancel_source, Unset):
            cancel_source = UNSET
        else:
            cancel_source = self.cancel_source

        quota: list[dict[str, Any]] | None | Unset
        if isinstance(self.quota, Unset):
            quota = UNSET
        elif isinstance(self.quota, list):
            quota = []
            for quota_type_0_item_data in self.quota:
                quota_type_0_item = quota_type_0_item_data.to_dict()
                quota.append(quota_type_0_item)


        else:
            quota = self.quota

        attended_at: None | str | Unset
        if isinstance(self.attended_at, Unset):
            attended_at = UNSET
        elif isinstance(self.attended_at, datetime.datetime):
            attended_at = self.attended_at.isoformat()
        else:
            attended_at = self.attended_at

        attended_by_name: None | str | Unset
        if isinstance(self.attended_by_name, Unset):
            attended_by_name = UNSET
        else:
            attended_by_name = self.attended_by_name

        attendance_method: None | str | Unset
        if isinstance(self.attendance_method, Unset):
            attendance_method = UNSET
        else:
            attendance_method = self.attendance_method

        seat_no: int | None | Unset
        if isinstance(self.seat_no, Unset):
            seat_no = UNSET
        else:
            seat_no = self.seat_no

        seat_type_id: None | str | Unset
        if isinstance(self.seat_type_id, Unset):
            seat_type_id = UNSET
        elif isinstance(self.seat_type_id, UUID):
            seat_type_id = str(self.seat_type_id)
        else:
            seat_type_id = self.seat_type_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "classScheduleId": class_schedule_id,
            "gymProfileId": gym_profile_id,
            "memberName": member_name,
            "subscriptionId": subscription_id,
            "bookingStatus": booking_status,
            "bookedAt": booked_at,
            "penaltyWaived": penalty_waived,
            "penaltyFlags": penalty_flags,
            "isOverflowSeat": is_overflow_seat,
            "companionCount": companion_count,
            "deductMode": deduct_mode,
        })
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if package_name is not UNSET:
            field_dict["packageName"] = package_name
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if penalty_applied is not UNSET:
            field_dict["penaltyApplied"] = penalty_applied
        if penalty_days is not UNSET:
            field_dict["penaltyDays"] = penalty_days
        if penalty_sessions is not UNSET:
            field_dict["penaltySessions"] = penalty_sessions
        if booked_by_user_id is not UNSET:
            field_dict["bookedByUserId"] = booked_by_user_id
        if class_name is not UNSET:
            field_dict["className"] = class_name
        if schedule_date is not UNSET:
            field_dict["scheduleDate"] = schedule_date
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if contract_code is not UNSET:
            field_dict["contractCode"] = contract_code
        if instructor_code is not UNSET:
            field_dict["instructorCode"] = instructor_code
        if instructor_name is not UNSET:
            field_dict["instructorName"] = instructor_name
        if cancel_source is not UNSET:
            field_dict["cancelSource"] = cancel_source
        if quota is not UNSET:
            field_dict["quota"] = quota
        if attended_at is not UNSET:
            field_dict["attendedAt"] = attended_at
        if attended_by_name is not UNSET:
            field_dict["attendedByName"] = attended_by_name
        if attendance_method is not UNSET:
            field_dict["attendanceMethod"] = attendance_method
        if seat_no is not UNSET:
            field_dict["seatNo"] = seat_no
        if seat_type_id is not UNSET:
            field_dict["seatTypeId"] = seat_type_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.class_quota_dto import ClassQuotaDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        class_schedule_id = UUID(d.pop("classScheduleId"))




        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_member_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_name = _parse_member_name(d.pop("memberName"))


        subscription_id = UUID(d.pop("subscriptionId"))




        def _parse_booking_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        booking_status = _parse_booking_status(d.pop("bookingStatus"))


        booked_at = datetime.datetime.fromisoformat(d.pop("bookedAt"))




        penalty_waived = d.pop("penaltyWaived")

        penalty_flags = d.pop("penaltyFlags")

        is_overflow_seat = d.pop("isOverflowSeat")

        companion_count = d.pop("companionCount")

        def _parse_deduct_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        deduct_mode = _parse_deduct_mode(d.pop("deductMode"))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        def _parse_package_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_name = _parse_package_name(d.pop("packageName", UNSET))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        def _parse_penalty_applied(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        penalty_applied = _parse_penalty_applied(d.pop("penaltyApplied", UNSET))


        def _parse_penalty_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        penalty_days = _parse_penalty_days(d.pop("penaltyDays", UNSET))


        def _parse_penalty_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        penalty_sessions = _parse_penalty_sessions(d.pop("penaltySessions", UNSET))


        def _parse_booked_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                booked_by_user_id_type_0 = UUID(data)



                return booked_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        booked_by_user_id = _parse_booked_by_user_id(d.pop("bookedByUserId", UNSET))


        def _parse_class_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_name = _parse_class_name(d.pop("className", UNSET))


        def _parse_schedule_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                schedule_date_type_0 = datetime.date.fromisoformat(data)



                return schedule_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        schedule_date = _parse_schedule_date(d.pop("scheduleDate", UNSET))


        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))


        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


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


        def _parse_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_code = _parse_contract_code(d.pop("contractCode", UNSET))


        def _parse_instructor_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_code = _parse_instructor_code(d.pop("instructorCode", UNSET))


        def _parse_instructor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructor_name = _parse_instructor_name(d.pop("instructorName", UNSET))


        def _parse_cancel_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_source = _parse_cancel_source(d.pop("cancelSource", UNSET))


        def _parse_quota(data: object) -> list[ClassQuotaDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quota_type_0 = []
                _quota_type_0 = data
                for quota_type_0_item_data in (_quota_type_0):
                    quota_type_0_item = ClassQuotaDto.from_dict(quota_type_0_item_data)



                    quota_type_0.append(quota_type_0_item)

                return quota_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClassQuotaDto] | None | Unset, data)

        quota = _parse_quota(d.pop("quota", UNSET))


        def _parse_attended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                attended_at_type_0 = datetime.datetime.fromisoformat(data)



                return attended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        attended_at = _parse_attended_at(d.pop("attendedAt", UNSET))


        def _parse_attended_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attended_by_name = _parse_attended_by_name(d.pop("attendedByName", UNSET))


        def _parse_attendance_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attendance_method = _parse_attendance_method(d.pop("attendanceMethod", UNSET))


        def _parse_seat_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        seat_no = _parse_seat_no(d.pop("seatNo", UNSET))


        def _parse_seat_type_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seat_type_id_type_0 = UUID(data)



                return seat_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        seat_type_id = _parse_seat_type_id(d.pop("seatTypeId", UNSET))


        class_booking_dto = cls(
            id=id,
            class_schedule_id=class_schedule_id,
            gym_profile_id=gym_profile_id,
            member_name=member_name,
            subscription_id=subscription_id,
            booking_status=booking_status,
            booked_at=booked_at,
            penalty_waived=penalty_waived,
            penalty_flags=penalty_flags,
            is_overflow_seat=is_overflow_seat,
            companion_count=companion_count,
            deduct_mode=deduct_mode,
            member_code=member_code,
            avatar_url=avatar_url,
            package_name=package_name,
            cancelled_at=cancelled_at,
            cancel_reason=cancel_reason,
            penalty_applied=penalty_applied,
            penalty_days=penalty_days,
            penalty_sessions=penalty_sessions,
            booked_by_user_id=booked_by_user_id,
            class_name=class_name,
            schedule_date=schedule_date,
            start_time=start_time,
            end_time=end_time,
            branch_name=branch_name,
            branch_id=branch_id,
            contract_code=contract_code,
            instructor_code=instructor_code,
            instructor_name=instructor_name,
            cancel_source=cancel_source,
            quota=quota,
            attended_at=attended_at,
            attended_by_name=attended_by_name,
            attendance_method=attendance_method,
            seat_no=seat_no,
            seat_type_id=seat_type_id,
        )

        return class_booking_dto

