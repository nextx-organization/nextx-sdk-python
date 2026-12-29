from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MembershipSettingsDto")



@_attrs_define
class MembershipSettingsDto:
    

    apply_group_discount: bool | Unset = UNSET
    group_review_basis: None | str | Unset = UNSET
    group_review_months: int | Unset = UNSET
    group_downgrade_notice_days: int | Unset = UNSET
    points_earn_basis: None | str | Unset = UNSET
    points_max_redeem_percent: float | None | Unset = UNSET
    restore_codes_on_full_return: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        apply_group_discount = self.apply_group_discount

        group_review_basis: None | str | Unset
        if isinstance(self.group_review_basis, Unset):
            group_review_basis = UNSET
        else:
            group_review_basis = self.group_review_basis

        group_review_months = self.group_review_months

        group_downgrade_notice_days = self.group_downgrade_notice_days

        points_earn_basis: None | str | Unset
        if isinstance(self.points_earn_basis, Unset):
            points_earn_basis = UNSET
        else:
            points_earn_basis = self.points_earn_basis

        points_max_redeem_percent: float | None | Unset
        if isinstance(self.points_max_redeem_percent, Unset):
            points_max_redeem_percent = UNSET
        else:
            points_max_redeem_percent = self.points_max_redeem_percent

        restore_codes_on_full_return = self.restore_codes_on_full_return


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if apply_group_discount is not UNSET:
            field_dict["applyGroupDiscount"] = apply_group_discount
        if group_review_basis is not UNSET:
            field_dict["groupReviewBasis"] = group_review_basis
        if group_review_months is not UNSET:
            field_dict["groupReviewMonths"] = group_review_months
        if group_downgrade_notice_days is not UNSET:
            field_dict["groupDowngradeNoticeDays"] = group_downgrade_notice_days
        if points_earn_basis is not UNSET:
            field_dict["pointsEarnBasis"] = points_earn_basis
        if points_max_redeem_percent is not UNSET:
            field_dict["pointsMaxRedeemPercent"] = points_max_redeem_percent
        if restore_codes_on_full_return is not UNSET:
            field_dict["restoreCodesOnFullReturn"] = restore_codes_on_full_return

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        apply_group_discount = d.pop("applyGroupDiscount", UNSET)

        def _parse_group_review_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_review_basis = _parse_group_review_basis(d.pop("groupReviewBasis", UNSET))


        group_review_months = d.pop("groupReviewMonths", UNSET)

        group_downgrade_notice_days = d.pop("groupDowngradeNoticeDays", UNSET)

        def _parse_points_earn_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        points_earn_basis = _parse_points_earn_basis(d.pop("pointsEarnBasis", UNSET))


        def _parse_points_max_redeem_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        points_max_redeem_percent = _parse_points_max_redeem_percent(d.pop("pointsMaxRedeemPercent", UNSET))


        restore_codes_on_full_return = d.pop("restoreCodesOnFullReturn", UNSET)

        membership_settings_dto = cls(
            apply_group_discount=apply_group_discount,
            group_review_basis=group_review_basis,
            group_review_months=group_review_months,
            group_downgrade_notice_days=group_downgrade_notice_days,
            points_earn_basis=points_earn_basis,
            points_max_redeem_percent=points_max_redeem_percent,
            restore_codes_on_full_return=restore_codes_on_full_return,
        )

        return membership_settings_dto

