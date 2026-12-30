from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MemberTotalsDto")



@_attrs_define
class MemberTotalsDto:
    

    total: int
    """ Tổng cộng """
    joined_today: int
    """ Số hội viên mới hôm nay """
    active: int
    """ Số đang hoạt động """
    expiring_soon: int
    """ Số hội viên sắp hết hạn """
    no_contract: int
    """ Số hội viên chưa có hợp đồng """
    can_view_total: bool
    """ Khoá có được xem tổng tiền không; `false` thì các ô tiền là `null` """
    total_sales: float | None | Unset = UNSET
    """ Tổng đã mua, VND """
    total_paid: float | None | Unset = UNSET
    """ Tổng đã trả, VND """
    total_debt: float | None | Unset = UNSET
    """ Tổng nợ, VND """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        joined_today = self.joined_today

        active = self.active

        expiring_soon = self.expiring_soon

        no_contract = self.no_contract

        can_view_total = self.can_view_total

        total_sales: float | None | Unset
        if isinstance(self.total_sales, Unset):
            total_sales = UNSET
        else:
            total_sales = self.total_sales

        total_paid: float | None | Unset
        if isinstance(self.total_paid, Unset):
            total_paid = UNSET
        else:
            total_paid = self.total_paid

        total_debt: float | None | Unset
        if isinstance(self.total_debt, Unset):
            total_debt = UNSET
        else:
            total_debt = self.total_debt


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "total": total,
            "joinedToday": joined_today,
            "active": active,
            "expiringSoon": expiring_soon,
            "noContract": no_contract,
            "canViewTotal": can_view_total,
        })
        if total_sales is not UNSET:
            field_dict["totalSales"] = total_sales
        if total_paid is not UNSET:
            field_dict["totalPaid"] = total_paid
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total")

        joined_today = d.pop("joinedToday")

        active = d.pop("active")

        expiring_soon = d.pop("expiringSoon")

        no_contract = d.pop("noContract")

        can_view_total = d.pop("canViewTotal")

        def _parse_total_sales(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_sales = _parse_total_sales(d.pop("totalSales", UNSET))


        def _parse_total_paid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_paid = _parse_total_paid(d.pop("totalPaid", UNSET))


        def _parse_total_debt(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_debt = _parse_total_debt(d.pop("totalDebt", UNSET))


        member_totals_dto = cls(
            total=total,
            joined_today=joined_today,
            active=active,
            expiring_soon=expiring_soon,
            no_contract=no_contract,
            can_view_total=can_view_total,
            total_sales=total_sales,
            total_paid=total_paid,
            total_debt=total_debt,
        )

        return member_totals_dto

