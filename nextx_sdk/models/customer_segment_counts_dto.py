from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.customer_segment_bucket import CustomerSegmentBucket





T = TypeVar("T", bound="CustomerSegmentCountsDto")



@_attrs_define
class CustomerSegmentCountsDto:
    

    vip_active: CustomerSegmentBucket | Unset = UNSET
    new_this_week: CustomerSegmentBucket | Unset = UNSET
    ready_to_upsell: CustomerSegmentBucket | Unset = UNSET
    marketable: CustomerSegmentBucket | Unset = UNSET
    blocked: CustomerSegmentBucket | Unset = UNSET
    total_active: int | Unset = UNSET
    """ Tổng số khách đang hoạt động """
    computed_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tính số liệu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.customer_segment_bucket import CustomerSegmentBucket # noqa: PLC0415
        vip_active: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vip_active, Unset):
            vip_active = self.vip_active.to_dict()

        new_this_week: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_this_week, Unset):
            new_this_week = self.new_this_week.to_dict()

        ready_to_upsell: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ready_to_upsell, Unset):
            ready_to_upsell = self.ready_to_upsell.to_dict()

        marketable: dict[str, Any] | Unset = UNSET
        if not isinstance(self.marketable, Unset):
            marketable = self.marketable.to_dict()

        blocked: dict[str, Any] | Unset = UNSET
        if not isinstance(self.blocked, Unset):
            blocked = self.blocked.to_dict()

        total_active = self.total_active

        computed_at: str | Unset = UNSET
        if not isinstance(self.computed_at, Unset):
            computed_at = self.computed_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if vip_active is not UNSET:
            field_dict["vipActive"] = vip_active
        if new_this_week is not UNSET:
            field_dict["newThisWeek"] = new_this_week
        if ready_to_upsell is not UNSET:
            field_dict["readyToUpsell"] = ready_to_upsell
        if marketable is not UNSET:
            field_dict["marketable"] = marketable
        if blocked is not UNSET:
            field_dict["blocked"] = blocked
        if total_active is not UNSET:
            field_dict["totalActive"] = total_active
        if computed_at is not UNSET:
            field_dict["computedAt"] = computed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_segment_bucket import CustomerSegmentBucket # noqa: PLC0415
        d = dict(src_dict)
        _vip_active = d.pop("vipActive", UNSET)
        vip_active: CustomerSegmentBucket | Unset
        if isinstance(_vip_active,  Unset):
            vip_active = UNSET
        else:
            vip_active = CustomerSegmentBucket.from_dict(_vip_active)




        _new_this_week = d.pop("newThisWeek", UNSET)
        new_this_week: CustomerSegmentBucket | Unset
        if isinstance(_new_this_week,  Unset):
            new_this_week = UNSET
        else:
            new_this_week = CustomerSegmentBucket.from_dict(_new_this_week)




        _ready_to_upsell = d.pop("readyToUpsell", UNSET)
        ready_to_upsell: CustomerSegmentBucket | Unset
        if isinstance(_ready_to_upsell,  Unset):
            ready_to_upsell = UNSET
        else:
            ready_to_upsell = CustomerSegmentBucket.from_dict(_ready_to_upsell)




        _marketable = d.pop("marketable", UNSET)
        marketable: CustomerSegmentBucket | Unset
        if isinstance(_marketable,  Unset):
            marketable = UNSET
        else:
            marketable = CustomerSegmentBucket.from_dict(_marketable)




        _blocked = d.pop("blocked", UNSET)
        blocked: CustomerSegmentBucket | Unset
        if isinstance(_blocked,  Unset):
            blocked = UNSET
        else:
            blocked = CustomerSegmentBucket.from_dict(_blocked)




        total_active = d.pop("totalActive", UNSET)

        _computed_at = d.pop("computedAt", UNSET)
        computed_at: datetime.datetime | Unset
        if isinstance(_computed_at,  Unset):
            computed_at = UNSET
        else:
            computed_at = datetime.datetime.fromisoformat(_computed_at)




        customer_segment_counts_dto = cls(
            vip_active=vip_active,
            new_this_week=new_this_week,
            ready_to_upsell=ready_to_upsell,
            marketable=marketable,
            blocked=blocked,
            total_active=total_active,
            computed_at=computed_at,
        )

        return customer_segment_counts_dto

