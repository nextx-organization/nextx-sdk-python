from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RetentionSummaryDto")



@_attrs_define
class RetentionSummaryDto:
    

    paying_customers: int | Unset = UNSET
    repeat: int | Unset = UNSET
    repeat_rate: float | Unset = UNSET
    median_days_between_purchases: float | None | Unset = UNSET
    new_cold: int | Unset = UNSET
    avg_lifetime_value: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        paying_customers = self.paying_customers

        repeat = self.repeat

        repeat_rate = self.repeat_rate

        median_days_between_purchases: float | None | Unset
        if isinstance(self.median_days_between_purchases, Unset):
            median_days_between_purchases = UNSET
        else:
            median_days_between_purchases = self.median_days_between_purchases

        new_cold = self.new_cold

        avg_lifetime_value = self.avg_lifetime_value


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if paying_customers is not UNSET:
            field_dict["payingCustomers"] = paying_customers
        if repeat is not UNSET:
            field_dict["repeat"] = repeat
        if repeat_rate is not UNSET:
            field_dict["repeatRate"] = repeat_rate
        if median_days_between_purchases is not UNSET:
            field_dict["medianDaysBetweenPurchases"] = median_days_between_purchases
        if new_cold is not UNSET:
            field_dict["newCold"] = new_cold
        if avg_lifetime_value is not UNSET:
            field_dict["avgLifetimeValue"] = avg_lifetime_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        paying_customers = d.pop("payingCustomers", UNSET)

        repeat = d.pop("repeat", UNSET)

        repeat_rate = d.pop("repeatRate", UNSET)

        def _parse_median_days_between_purchases(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_days_between_purchases = _parse_median_days_between_purchases(d.pop("medianDaysBetweenPurchases", UNSET))


        new_cold = d.pop("newCold", UNSET)

        avg_lifetime_value = d.pop("avgLifetimeValue", UNSET)

        retention_summary_dto = cls(
            paying_customers=paying_customers,
            repeat=repeat,
            repeat_rate=repeat_rate,
            median_days_between_purchases=median_days_between_purchases,
            new_cold=new_cold,
            avg_lifetime_value=avg_lifetime_value,
        )

        return retention_summary_dto

