from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FleetTerms")



@_attrs_define
class FleetTerms:
    

    credit_limit: int | Unset = UNSET
    """ Hạn mức công nợ, VND """
    due_days: int | Unset = UNSET
    """ Số ngày được nợ """
    labor_discount_percent: float | Unset = UNSET
    """ Giảm tiền công, % """
    approver_name: None | str | Unset = UNSET
    """ Tên người duyệt báo giá """
    approver_phone: None | str | Unset = UNSET
    """ Số điện thoại người duyệt báo giá """
    auto_approve_below: int | Unset = UNSET
    """ Tự duyệt báo giá dưới mức này, VND """





    def to_dict(self) -> dict[str, Any]:
        credit_limit = self.credit_limit

        due_days = self.due_days

        labor_discount_percent = self.labor_discount_percent

        approver_name: None | str | Unset
        if isinstance(self.approver_name, Unset):
            approver_name = UNSET
        else:
            approver_name = self.approver_name

        approver_phone: None | str | Unset
        if isinstance(self.approver_phone, Unset):
            approver_phone = UNSET
        else:
            approver_phone = self.approver_phone

        auto_approve_below = self.auto_approve_below


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if credit_limit is not UNSET:
            field_dict["creditLimit"] = credit_limit
        if due_days is not UNSET:
            field_dict["dueDays"] = due_days
        if labor_discount_percent is not UNSET:
            field_dict["laborDiscountPercent"] = labor_discount_percent
        if approver_name is not UNSET:
            field_dict["approverName"] = approver_name
        if approver_phone is not UNSET:
            field_dict["approverPhone"] = approver_phone
        if auto_approve_below is not UNSET:
            field_dict["autoApproveBelow"] = auto_approve_below

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credit_limit = d.pop("creditLimit", UNSET)

        due_days = d.pop("dueDays", UNSET)

        labor_discount_percent = d.pop("laborDiscountPercent", UNSET)

        def _parse_approver_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approver_name = _parse_approver_name(d.pop("approverName", UNSET))


        def _parse_approver_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approver_phone = _parse_approver_phone(d.pop("approverPhone", UNSET))


        auto_approve_below = d.pop("autoApproveBelow", UNSET)

        fleet_terms = cls(
            credit_limit=credit_limit,
            due_days=due_days,
            labor_discount_percent=labor_discount_percent,
            approver_name=approver_name,
            approver_phone=approver_phone,
            auto_approve_below=auto_approve_below,
        )

        return fleet_terms

