from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.subscription_time_slot_dto import SubscriptionTimeSlotDto





T = TypeVar("T", bound="SubscriptionTimeSlotsDto")



@_attrs_define
class SubscriptionTimeSlotsDto:
    

    restricted: bool
    allowed_now: bool
    days_of_week: list[str] | None
    """ Các thứ trong tuần """
    slots: list[SubscriptionTimeSlotDto] | None





    def to_dict(self) -> dict[str, Any]:
        from ..models.subscription_time_slot_dto import SubscriptionTimeSlotDto # noqa: PLC0415
        restricted = self.restricted

        allowed_now = self.allowed_now

        days_of_week: list[str] | None
        if isinstance(self.days_of_week, list):
            days_of_week = self.days_of_week


        else:
            days_of_week = self.days_of_week

        slots: list[dict[str, Any]] | None
        if isinstance(self.slots, list):
            slots = []
            for slots_type_0_item_data in self.slots:
                slots_type_0_item = slots_type_0_item_data.to_dict()
                slots.append(slots_type_0_item)


        else:
            slots = self.slots


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "restricted": restricted,
            "allowedNow": allowed_now,
            "daysOfWeek": days_of_week,
            "slots": slots,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.subscription_time_slot_dto import SubscriptionTimeSlotDto # noqa: PLC0415
        d = dict(src_dict)
        restricted = d.pop("restricted")

        allowed_now = d.pop("allowedNow")

        def _parse_days_of_week(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_of_week_type_0 = cast(list[str], data)

                return days_of_week_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        days_of_week = _parse_days_of_week(d.pop("daysOfWeek"))


        def _parse_slots(data: object) -> list[SubscriptionTimeSlotDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                slots_type_0 = []
                _slots_type_0 = data
                for slots_type_0_item_data in (_slots_type_0):
                    slots_type_0_item = SubscriptionTimeSlotDto.from_dict(slots_type_0_item_data)



                    slots_type_0.append(slots_type_0_item)

                return slots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SubscriptionTimeSlotDto] | None, data)

        slots = _parse_slots(d.pop("slots"))


        subscription_time_slots_dto = cls(
            restricted=restricted,
            allowed_now=allowed_now,
            days_of_week=days_of_week,
            slots=slots,
        )

        return subscription_time_slots_dto

