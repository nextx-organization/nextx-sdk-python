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






T = TypeVar("T", bound="ProfileEnrollmentDto")



@_attrs_define
class ProfileEnrollmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    class_id: UUID | Unset = UNSET
    """ Id lớp """
    class_code: None | str | Unset = UNSET
    """ Mã lớp """
    class_name: None | str | Unset = UNSET
    """ Tên lớp """
    coach_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    start_date: datetime.date | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    days_mask: int | Unset = UNSET
    """ Các ngày học trong tuần, cộng dồn: chủ nhật 1, thứ hai 2, thứ ba 4, thứ tư 8, thứ năm 16, thứ sáu 32, thứ
    bảy 64 """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    sessions_used: int | Unset = UNSET
    """ Số buổi đã dùng """
    sessions_allowed: int | None | Unset = UNSET
    """ Số buổi được học, `null` là trọn khoá """
    price_snapshot: float | Unset = UNSET
    """ Học phí lúc đăng ký, VND """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    remaining_amount: float | Unset = UNSET
    """ Số tiền còn lại, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        class_id: str | Unset = UNSET
        if not isinstance(self.class_id, Unset):
            class_id = str(self.class_id)

        class_code: None | str | Unset
        if isinstance(self.class_code, Unset):
            class_code = UNSET
        else:
            class_code = self.class_code

        class_name: None | str | Unset
        if isinstance(self.class_name, Unset):
            class_name = UNSET
        else:
            class_name = self.class_name

        coach_name: None | str | Unset
        if isinstance(self.coach_name, Unset):
            coach_name = UNSET
        else:
            coach_name = self.coach_name

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        start_time = self.start_time

        end_time = self.end_time

        days_mask = self.days_mask

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        sessions_used = self.sessions_used

        sessions_allowed: int | None | Unset
        if isinstance(self.sessions_allowed, Unset):
            sessions_allowed = UNSET
        else:
            sessions_allowed = self.sessions_allowed

        price_snapshot = self.price_snapshot

        paid_amount = self.paid_amount

        remaining_amount = self.remaining_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if class_id is not UNSET:
            field_dict["classId"] = class_id
        if class_code is not UNSET:
            field_dict["classCode"] = class_code
        if class_name is not UNSET:
            field_dict["className"] = class_name
        if coach_name is not UNSET:
            field_dict["coachName"] = coach_name
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if days_mask is not UNSET:
            field_dict["daysMask"] = days_mask
        if status is not UNSET:
            field_dict["status"] = status
        if sessions_used is not UNSET:
            field_dict["sessionsUsed"] = sessions_used
        if sessions_allowed is not UNSET:
            field_dict["sessionsAllowed"] = sessions_allowed
        if price_snapshot is not UNSET:
            field_dict["priceSnapshot"] = price_snapshot
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if remaining_amount is not UNSET:
            field_dict["remainingAmount"] = remaining_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _class_id = d.pop("classId", UNSET)
        class_id: UUID | Unset
        if isinstance(_class_id,  Unset):
            class_id = UNSET
        else:
            class_id = UUID(_class_id)




        def _parse_class_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_code = _parse_class_code(d.pop("classCode", UNSET))


        def _parse_class_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_name = _parse_class_name(d.pop("className", UNSET))


        def _parse_coach_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        coach_name = _parse_coach_name(d.pop("coachName", UNSET))


        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)




        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        days_mask = d.pop("daysMask", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        sessions_used = d.pop("sessionsUsed", UNSET)

        def _parse_sessions_allowed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sessions_allowed = _parse_sessions_allowed(d.pop("sessionsAllowed", UNSET))


        price_snapshot = d.pop("priceSnapshot", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        remaining_amount = d.pop("remainingAmount", UNSET)

        profile_enrollment_dto = cls(
            id=id,
            class_id=class_id,
            class_code=class_code,
            class_name=class_name,
            coach_name=coach_name,
            start_date=start_date,
            end_date=end_date,
            start_time=start_time,
            end_time=end_time,
            days_mask=days_mask,
            status=status,
            sessions_used=sessions_used,
            sessions_allowed=sessions_allowed,
            price_snapshot=price_snapshot,
            paid_amount=paid_amount,
            remaining_amount=remaining_amount,
        )

        return profile_enrollment_dto

