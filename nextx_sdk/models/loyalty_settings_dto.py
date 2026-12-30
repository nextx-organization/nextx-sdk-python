from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LoyaltySettingsDto")



@_attrs_define
class LoyaltySettingsDto:
    

    loyalty_enabled: bool | Unset = UNSET
    points_earn_rate: float | Unset = UNSET
    points_redeem_rate: float | Unset = UNSET
    min_points_to_redeem: int | Unset = UNSET
    points_expire_after_days: int | None | Unset = UNSET
    points_rounding_mode: None | str | Unset = UNSET
    points_adjust_approval_threshold: int | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        loyalty_enabled = self.loyalty_enabled

        points_earn_rate = self.points_earn_rate

        points_redeem_rate = self.points_redeem_rate

        min_points_to_redeem = self.min_points_to_redeem

        points_expire_after_days: int | None | Unset
        if isinstance(self.points_expire_after_days, Unset):
            points_expire_after_days = UNSET
        else:
            points_expire_after_days = self.points_expire_after_days

        points_rounding_mode: None | str | Unset
        if isinstance(self.points_rounding_mode, Unset):
            points_rounding_mode = UNSET
        else:
            points_rounding_mode = self.points_rounding_mode

        points_adjust_approval_threshold: int | None | Unset
        if isinstance(self.points_adjust_approval_threshold, Unset):
            points_adjust_approval_threshold = UNSET
        else:
            points_adjust_approval_threshold = self.points_adjust_approval_threshold


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if loyalty_enabled is not UNSET:
            field_dict["loyaltyEnabled"] = loyalty_enabled
        if points_earn_rate is not UNSET:
            field_dict["pointsEarnRate"] = points_earn_rate
        if points_redeem_rate is not UNSET:
            field_dict["pointsRedeemRate"] = points_redeem_rate
        if min_points_to_redeem is not UNSET:
            field_dict["minPointsToRedeem"] = min_points_to_redeem
        if points_expire_after_days is not UNSET:
            field_dict["pointsExpireAfterDays"] = points_expire_after_days
        if points_rounding_mode is not UNSET:
            field_dict["pointsRoundingMode"] = points_rounding_mode
        if points_adjust_approval_threshold is not UNSET:
            field_dict["pointsAdjustApprovalThreshold"] = points_adjust_approval_threshold

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        loyalty_enabled = d.pop("loyaltyEnabled", UNSET)

        points_earn_rate = d.pop("pointsEarnRate", UNSET)

        points_redeem_rate = d.pop("pointsRedeemRate", UNSET)

        min_points_to_redeem = d.pop("minPointsToRedeem", UNSET)

        def _parse_points_expire_after_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        points_expire_after_days = _parse_points_expire_after_days(d.pop("pointsExpireAfterDays", UNSET))


        def _parse_points_rounding_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        points_rounding_mode = _parse_points_rounding_mode(d.pop("pointsRoundingMode", UNSET))


        def _parse_points_adjust_approval_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        points_adjust_approval_threshold = _parse_points_adjust_approval_threshold(d.pop("pointsAdjustApprovalThreshold", UNSET))


        loyalty_settings_dto = cls(
            loyalty_enabled=loyalty_enabled,
            points_earn_rate=points_earn_rate,
            points_redeem_rate=points_redeem_rate,
            min_points_to_redeem=min_points_to_redeem,
            points_expire_after_days=points_expire_after_days,
            points_rounding_mode=points_rounding_mode,
            points_adjust_approval_threshold=points_adjust_approval_threshold,
        )

        return loyalty_settings_dto

