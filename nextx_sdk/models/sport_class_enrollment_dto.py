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






T = TypeVar("T", bound="SportClassEnrollmentDto")



@_attrs_define
class SportClassEnrollmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    class_id: UUID | Unset = UNSET
    """ Id lớp """
    class_code: None | str | Unset = UNSET
    """ Mã lớp """
    profile_id: UUID | Unset = UNSET
    """ Id người chơi """
    profile_name: None | str | Unset = UNSET
    """ Tên người chơi """
    profile_phone: None | str | Unset = UNSET
    """ Số điện thoại người chơi """
    enrolled_at: datetime.datetime | Unset = UNSET
    """ Thời điểm đăng ký """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    price_snapshot: float | Unset = UNSET
    """ Học phí lúc đăng ký, VND """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    remaining_amount: float | Unset = UNSET
    """ Số tiền còn lại, VND """
    sessions_allowed: int | None | Unset = UNSET
    """ Số buổi được học, `null` là trọn khoá """
    sessions_used: int | Unset = UNSET
    """ Số buổi đã dùng """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """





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

        profile_id: str | Unset = UNSET
        if not isinstance(self.profile_id, Unset):
            profile_id = str(self.profile_id)

        profile_name: None | str | Unset
        if isinstance(self.profile_name, Unset):
            profile_name = UNSET
        else:
            profile_name = self.profile_name

        profile_phone: None | str | Unset
        if isinstance(self.profile_phone, Unset):
            profile_phone = UNSET
        else:
            profile_phone = self.profile_phone

        enrolled_at: str | Unset = UNSET
        if not isinstance(self.enrolled_at, Unset):
            enrolled_at = self.enrolled_at.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        price_snapshot = self.price_snapshot

        paid_amount = self.paid_amount

        remaining_amount = self.remaining_amount

        sessions_allowed: int | None | Unset
        if isinstance(self.sessions_allowed, Unset):
            sessions_allowed = UNSET
        else:
            sessions_allowed = self.sessions_allowed

        sessions_used = self.sessions_used

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if class_id is not UNSET:
            field_dict["classId"] = class_id
        if class_code is not UNSET:
            field_dict["classCode"] = class_code
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if profile_name is not UNSET:
            field_dict["profileName"] = profile_name
        if profile_phone is not UNSET:
            field_dict["profilePhone"] = profile_phone
        if enrolled_at is not UNSET:
            field_dict["enrolledAt"] = enrolled_at
        if status is not UNSET:
            field_dict["status"] = status
        if price_snapshot is not UNSET:
            field_dict["priceSnapshot"] = price_snapshot
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if remaining_amount is not UNSET:
            field_dict["remainingAmount"] = remaining_amount
        if sessions_allowed is not UNSET:
            field_dict["sessionsAllowed"] = sessions_allowed
        if sessions_used is not UNSET:
            field_dict["sessionsUsed"] = sessions_used
        if note is not UNSET:
            field_dict["note"] = note
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason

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


        _profile_id = d.pop("profileId", UNSET)
        profile_id: UUID | Unset
        if isinstance(_profile_id,  Unset):
            profile_id = UNSET
        else:
            profile_id = UUID(_profile_id)




        def _parse_profile_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_name = _parse_profile_name(d.pop("profileName", UNSET))


        def _parse_profile_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_phone = _parse_profile_phone(d.pop("profilePhone", UNSET))


        _enrolled_at = d.pop("enrolledAt", UNSET)
        enrolled_at: datetime.datetime | Unset
        if isinstance(_enrolled_at,  Unset):
            enrolled_at = UNSET
        else:
            enrolled_at = datetime.datetime.fromisoformat(_enrolled_at)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        price_snapshot = d.pop("priceSnapshot", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        remaining_amount = d.pop("remainingAmount", UNSET)

        def _parse_sessions_allowed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sessions_allowed = _parse_sessions_allowed(d.pop("sessionsAllowed", UNSET))


        sessions_used = d.pop("sessionsUsed", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        sport_class_enrollment_dto = cls(
            id=id,
            class_id=class_id,
            class_code=class_code,
            profile_id=profile_id,
            profile_name=profile_name,
            profile_phone=profile_phone,
            enrolled_at=enrolled_at,
            status=status,
            price_snapshot=price_snapshot,
            paid_amount=paid_amount,
            remaining_amount=remaining_amount,
            sessions_allowed=sessions_allowed,
            sessions_used=sessions_used,
            note=note,
            cancel_reason=cancel_reason,
        )

        return sport_class_enrollment_dto

