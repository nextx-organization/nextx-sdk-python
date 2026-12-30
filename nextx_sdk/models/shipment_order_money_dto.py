from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ShipmentOrderMoneyDto")



@_attrs_define
class ShipmentOrderMoneyDto:
    

    shipping_fee: float | Unset = UNSET
    """ Phí giao hàng, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    debt_amount: float | Unset = UNSET
    """ Số tiền còn nợ, VND """
    cod_amount: float | None | Unset = UNSET
    """ Tiền thu hộ khi giao, VND """
    freeship_code: None | str | Unset = UNSET
    """ Mã miễn phí giao """
    freeship_discount: float | Unset = UNSET
    """ Tiền giảm phí giao, VND """





    def to_dict(self) -> dict[str, Any]:
        shipping_fee = self.shipping_fee

        total = self.total

        debt_amount = self.debt_amount

        cod_amount: float | None | Unset
        if isinstance(self.cod_amount, Unset):
            cod_amount = UNSET
        else:
            cod_amount = self.cod_amount

        freeship_code: None | str | Unset
        if isinstance(self.freeship_code, Unset):
            freeship_code = UNSET
        else:
            freeship_code = self.freeship_code

        freeship_discount = self.freeship_discount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if total is not UNSET:
            field_dict["total"] = total
        if debt_amount is not UNSET:
            field_dict["debtAmount"] = debt_amount
        if cod_amount is not UNSET:
            field_dict["codAmount"] = cod_amount
        if freeship_code is not UNSET:
            field_dict["freeshipCode"] = freeship_code
        if freeship_discount is not UNSET:
            field_dict["freeshipDiscount"] = freeship_discount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipping_fee = d.pop("shippingFee", UNSET)

        total = d.pop("total", UNSET)

        debt_amount = d.pop("debtAmount", UNSET)

        def _parse_cod_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cod_amount = _parse_cod_amount(d.pop("codAmount", UNSET))


        def _parse_freeship_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        freeship_code = _parse_freeship_code(d.pop("freeshipCode", UNSET))


        freeship_discount = d.pop("freeshipDiscount", UNSET)

        shipment_order_money_dto = cls(
            shipping_fee=shipping_fee,
            total=total,
            debt_amount=debt_amount,
            cod_amount=cod_amount,
            freeship_code=freeship_code,
            freeship_discount=freeship_discount,
        )

        return shipment_order_money_dto

