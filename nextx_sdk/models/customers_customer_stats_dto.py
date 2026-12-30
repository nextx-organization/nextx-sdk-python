from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.customers_customer_stats_dto_by_tier_type_0 import CustomersCustomerStatsDtoByTierType0





T = TypeVar("T", bound="CustomersCustomerStatsDto")



@_attrs_define
class CustomersCustomerStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    active: int | Unset = UNSET
    """ Số đang hoạt động """
    inactive: int | Unset = UNSET
    """ Số khách ngừng hoạt động """
    blocked: int | Unset = UNSET
    """ Số khách đang bị chặn """
    average_ltv: float | Unset = UNSET
    """ Chi tiêu tích luỹ trung bình mỗi khách, VND """
    total_ltv: float | Unset = UNSET
    """ Tổng chi tiêu tích luỹ, VND """
    by_tier: CustomersCustomerStatsDtoByTierType0 | None | Unset = UNSET
    """ Số khách theo hạng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.customers_customer_stats_dto_by_tier_type_0 import CustomersCustomerStatsDtoByTierType0 # noqa: PLC0415
        total = self.total

        active = self.active

        inactive = self.inactive

        blocked = self.blocked

        average_ltv = self.average_ltv

        total_ltv = self.total_ltv

        by_tier: dict[str, Any] | None | Unset
        if isinstance(self.by_tier, Unset):
            by_tier = UNSET
        elif isinstance(self.by_tier, CustomersCustomerStatsDtoByTierType0):
            by_tier = self.by_tier.to_dict()
        else:
            by_tier = self.by_tier


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if active is not UNSET:
            field_dict["active"] = active
        if inactive is not UNSET:
            field_dict["inactive"] = inactive
        if blocked is not UNSET:
            field_dict["blocked"] = blocked
        if average_ltv is not UNSET:
            field_dict["averageLtv"] = average_ltv
        if total_ltv is not UNSET:
            field_dict["totalLtv"] = total_ltv
        if by_tier is not UNSET:
            field_dict["byTier"] = by_tier

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customers_customer_stats_dto_by_tier_type_0 import CustomersCustomerStatsDtoByTierType0 # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        active = d.pop("active", UNSET)

        inactive = d.pop("inactive", UNSET)

        blocked = d.pop("blocked", UNSET)

        average_ltv = d.pop("averageLtv", UNSET)

        total_ltv = d.pop("totalLtv", UNSET)

        def _parse_by_tier(data: object) -> CustomersCustomerStatsDtoByTierType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                by_tier_type_0 = CustomersCustomerStatsDtoByTierType0.from_dict(data)



                return by_tier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomersCustomerStatsDtoByTierType0 | None | Unset, data)

        by_tier = _parse_by_tier(d.pop("byTier", UNSET))


        customers_customer_stats_dto = cls(
            total=total,
            active=active,
            inactive=inactive,
            blocked=blocked,
            average_ltv=average_ltv,
            total_ltv=total_ltv,
            by_tier=by_tier,
        )

        return customers_customer_stats_dto

