from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DiningExtras")



@_attrs_define
class DiningExtras:
    

    require_shift: bool | Unset = UNSET
    allow_bill_time: bool | Unset = UNSET
    day_start_minutes: int | Unset = UNSET
    receipt_copies: int | Unset = UNSET
    reservation_remind_minutes: int | Unset = UNSET
    allow_open_dish: bool | Unset = UNSET
    open_product_id: None | Unset | UUID = UNSET
    delivery_product_id: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        require_shift = self.require_shift

        allow_bill_time = self.allow_bill_time

        day_start_minutes = self.day_start_minutes

        receipt_copies = self.receipt_copies

        reservation_remind_minutes = self.reservation_remind_minutes

        allow_open_dish = self.allow_open_dish

        open_product_id: None | str | Unset
        if isinstance(self.open_product_id, Unset):
            open_product_id = UNSET
        elif isinstance(self.open_product_id, UUID):
            open_product_id = str(self.open_product_id)
        else:
            open_product_id = self.open_product_id

        delivery_product_id: None | str | Unset
        if isinstance(self.delivery_product_id, Unset):
            delivery_product_id = UNSET
        elif isinstance(self.delivery_product_id, UUID):
            delivery_product_id = str(self.delivery_product_id)
        else:
            delivery_product_id = self.delivery_product_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if require_shift is not UNSET:
            field_dict["requireShift"] = require_shift
        if allow_bill_time is not UNSET:
            field_dict["allowBillTime"] = allow_bill_time
        if day_start_minutes is not UNSET:
            field_dict["dayStartMinutes"] = day_start_minutes
        if receipt_copies is not UNSET:
            field_dict["receiptCopies"] = receipt_copies
        if reservation_remind_minutes is not UNSET:
            field_dict["reservationRemindMinutes"] = reservation_remind_minutes
        if allow_open_dish is not UNSET:
            field_dict["allowOpenDish"] = allow_open_dish
        if open_product_id is not UNSET:
            field_dict["openProductId"] = open_product_id
        if delivery_product_id is not UNSET:
            field_dict["deliveryProductId"] = delivery_product_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        require_shift = d.pop("requireShift", UNSET)

        allow_bill_time = d.pop("allowBillTime", UNSET)

        day_start_minutes = d.pop("dayStartMinutes", UNSET)

        receipt_copies = d.pop("receiptCopies", UNSET)

        reservation_remind_minutes = d.pop("reservationRemindMinutes", UNSET)

        allow_open_dish = d.pop("allowOpenDish", UNSET)

        def _parse_open_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                open_product_id_type_0 = UUID(data)



                return open_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        open_product_id = _parse_open_product_id(d.pop("openProductId", UNSET))


        def _parse_delivery_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_product_id_type_0 = UUID(data)



                return delivery_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        delivery_product_id = _parse_delivery_product_id(d.pop("deliveryProductId", UNSET))


        dining_extras = cls(
            require_shift=require_shift,
            allow_bill_time=allow_bill_time,
            day_start_minutes=day_start_minutes,
            receipt_copies=receipt_copies,
            reservation_remind_minutes=reservation_remind_minutes,
            allow_open_dish=allow_open_dish,
            open_product_id=open_product_id,
            delivery_product_id=delivery_product_id,
        )

        return dining_extras

