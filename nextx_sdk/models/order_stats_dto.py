from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_stats_snapshot_dto import OrderStatsSnapshotDto





T = TypeVar("T", bound="OrderStatsDto")



@_attrs_define
class OrderStatsDto:
    

    current: OrderStatsSnapshotDto | Unset = UNSET
    previous_month: OrderStatsSnapshotDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_stats_snapshot_dto import OrderStatsSnapshotDto # noqa: PLC0415
        current: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current, Unset):
            current = self.current.to_dict()

        previous_month: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous_month, Unset):
            previous_month = self.previous_month.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if current is not UNSET:
            field_dict["current"] = current
        if previous_month is not UNSET:
            field_dict["previousMonth"] = previous_month

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_stats_snapshot_dto import OrderStatsSnapshotDto # noqa: PLC0415
        d = dict(src_dict)
        _current = d.pop("current", UNSET)
        current: OrderStatsSnapshotDto | Unset
        if isinstance(_current,  Unset):
            current = UNSET
        else:
            current = OrderStatsSnapshotDto.from_dict(_current)




        _previous_month = d.pop("previousMonth", UNSET)
        previous_month: OrderStatsSnapshotDto | Unset
        if isinstance(_previous_month,  Unset):
            previous_month = UNSET
        else:
            previous_month = OrderStatsSnapshotDto.from_dict(_previous_month)




        order_stats_dto = cls(
            current=current,
            previous_month=previous_month,
        )

        return order_stats_dto

