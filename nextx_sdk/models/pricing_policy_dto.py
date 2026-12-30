from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PricingPolicyDto")



@_attrs_define
class PricingPolicyDto:
    

    pricing_resolve_enabled: bool | Unset = UNSET
    max_manual_discount_percent: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        pricing_resolve_enabled = self.pricing_resolve_enabled

        max_manual_discount_percent = self.max_manual_discount_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if pricing_resolve_enabled is not UNSET:
            field_dict["pricingResolveEnabled"] = pricing_resolve_enabled
        if max_manual_discount_percent is not UNSET:
            field_dict["maxManualDiscountPercent"] = max_manual_discount_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pricing_resolve_enabled = d.pop("pricingResolveEnabled", UNSET)

        max_manual_discount_percent = d.pop("maxManualDiscountPercent", UNSET)

        pricing_policy_dto = cls(
            pricing_resolve_enabled=pricing_resolve_enabled,
            max_manual_discount_percent=max_manual_discount_percent,
        )

        return pricing_policy_dto

