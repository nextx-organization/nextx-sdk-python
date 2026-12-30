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






T = TypeVar("T", bound="LoyaltyMemberDto")



@_attrs_define
class LoyaltyMemberDto:
    

    profile_id: UUID | Unset = UNSET
    """ Id người chơi """
    member_code: None | str | Unset = UNSET
    """ Mã người chơi """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    point_balance: int | Unset = UNSET
    """ Số điểm hiện có """
    points_earned_total: int | Unset = UNSET
    """ Tổng điểm đã nhận """
    last_earned_at: datetime.datetime | None | Unset = UNSET
    """ Lần nhận điểm gần nhất """





    def to_dict(self) -> dict[str, Any]:
        profile_id: str | Unset = UNSET
        if not isinstance(self.profile_id, Unset):
            profile_id = str(self.profile_id)

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        point_balance = self.point_balance

        points_earned_total = self.points_earned_total

        last_earned_at: None | str | Unset
        if isinstance(self.last_earned_at, Unset):
            last_earned_at = UNSET
        elif isinstance(self.last_earned_at, datetime.datetime):
            last_earned_at = self.last_earned_at.isoformat()
        else:
            last_earned_at = self.last_earned_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if point_balance is not UNSET:
            field_dict["pointBalance"] = point_balance
        if points_earned_total is not UNSET:
            field_dict["pointsEarnedTotal"] = points_earned_total
        if last_earned_at is not UNSET:
            field_dict["lastEarnedAt"] = last_earned_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _profile_id = d.pop("profileId", UNSET)
        profile_id: UUID | Unset
        if isinstance(_profile_id,  Unset):
            profile_id = UNSET
        else:
            profile_id = UUID(_profile_id)




        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        point_balance = d.pop("pointBalance", UNSET)

        points_earned_total = d.pop("pointsEarnedTotal", UNSET)

        def _parse_last_earned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_earned_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_earned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_earned_at = _parse_last_earned_at(d.pop("lastEarnedAt", UNSET))


        loyalty_member_dto = cls(
            profile_id=profile_id,
            member_code=member_code,
            full_name=full_name,
            phone=phone,
            point_balance=point_balance,
            points_earned_total=points_earned_total,
            last_earned_at=last_earned_at,
        )

        return loyalty_member_dto

