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






T = TypeVar("T", bound="MemberWalletDto")



@_attrs_define
class MemberWalletDto:
    

    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    enabled: bool
    """ Phòng tập có đang bật ví hội viên không """
    balance: float
    """ Số dư ví, VND """
    total_in: float
    """ Tổng tiền đã vào ví, VND """
    total_out: float
    """ Tổng tiền đã dùng, VND """
    can_adjust: bool
    """ Khoá có quyền điều chỉnh ví không """
    can_top_up: bool
    """ Khoá có quyền nạp ví không """
    total_promo: float
    """ Tổng tiền khuyến mãi đã cộng vào ví, VND """
    last_entry_at: datetime.datetime | None | Unset = UNSET
    """ Lần biến động gần nhất """





    def to_dict(self) -> dict[str, Any]:
        gym_profile_id = str(self.gym_profile_id)

        enabled = self.enabled

        balance = self.balance

        total_in = self.total_in

        total_out = self.total_out

        can_adjust = self.can_adjust

        can_top_up = self.can_top_up

        total_promo = self.total_promo

        last_entry_at: None | str | Unset
        if isinstance(self.last_entry_at, Unset):
            last_entry_at = UNSET
        elif isinstance(self.last_entry_at, datetime.datetime):
            last_entry_at = self.last_entry_at.isoformat()
        else:
            last_entry_at = self.last_entry_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "gymProfileId": gym_profile_id,
            "enabled": enabled,
            "balance": balance,
            "totalIn": total_in,
            "totalOut": total_out,
            "canAdjust": can_adjust,
            "canTopUp": can_top_up,
            "totalPromo": total_promo,
        })
        if last_entry_at is not UNSET:
            field_dict["lastEntryAt"] = last_entry_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gym_profile_id = UUID(d.pop("gymProfileId"))




        enabled = d.pop("enabled")

        balance = d.pop("balance")

        total_in = d.pop("totalIn")

        total_out = d.pop("totalOut")

        can_adjust = d.pop("canAdjust")

        can_top_up = d.pop("canTopUp")

        total_promo = d.pop("totalPromo")

        def _parse_last_entry_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_entry_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_entry_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_entry_at = _parse_last_entry_at(d.pop("lastEntryAt", UNSET))


        member_wallet_dto = cls(
            gym_profile_id=gym_profile_id,
            enabled=enabled,
            balance=balance,
            total_in=total_in,
            total_out=total_out,
            can_adjust=can_adjust,
            can_top_up=can_top_up,
            total_promo=total_promo,
            last_entry_at=last_entry_at,
        )

        return member_wallet_dto

