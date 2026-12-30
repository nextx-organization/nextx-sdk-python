from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TeetimeBookingAddonDto")



@_attrs_define
class TeetimeBookingAddonDto:
    

    addon_id: UUID | Unset = UNSET
    """ Id dịch vụ thêm """
    addon_name: None | str | Unset = UNSET
    """ Tên dịch vụ thêm """
    quantity: int | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    subtotal: int | Unset = UNSET
    """ Tạm tính, VND """





    def to_dict(self) -> dict[str, Any]:
        addon_id: str | Unset = UNSET
        if not isinstance(self.addon_id, Unset):
            addon_id = str(self.addon_id)

        addon_name: None | str | Unset
        if isinstance(self.addon_name, Unset):
            addon_name = UNSET
        else:
            addon_name = self.addon_name

        quantity = self.quantity

        unit_price = self.unit_price

        subtotal = self.subtotal


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if addon_id is not UNSET:
            field_dict["addonId"] = addon_id
        if addon_name is not UNSET:
            field_dict["addonName"] = addon_name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _addon_id = d.pop("addonId", UNSET)
        addon_id: UUID | Unset
        if isinstance(_addon_id,  Unset):
            addon_id = UNSET
        else:
            addon_id = UUID(_addon_id)




        def _parse_addon_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addon_name = _parse_addon_name(d.pop("addonName", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        teetime_booking_addon_dto = cls(
            addon_id=addon_id,
            addon_name=addon_name,
            quantity=quantity,
            unit_price=unit_price,
            subtotal=subtotal,
        )

        return teetime_booking_addon_dto

