from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderVoucherDto")



@_attrs_define
class OrderVoucherDto:
    

    code: None | str | Unset = UNSET
    """ Mã """
    effect: None | str | Unset = UNSET
    """ Tác dụng của phiếu """
    discount_kind: None | str | Unset = UNSET
    """ Kiểu giảm """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    shipping_discount: float | Unset = UNSET
    """ Tiền giảm phí giao, VND """
    value_amount: float | Unset = UNSET
    """ Giá trị, VND """





    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        effect: None | str | Unset
        if isinstance(self.effect, Unset):
            effect = UNSET
        else:
            effect = self.effect

        discount_kind: None | str | Unset
        if isinstance(self.discount_kind, Unset):
            discount_kind = UNSET
        else:
            discount_kind = self.discount_kind

        discount_value: float | None | Unset
        if isinstance(self.discount_value, Unset):
            discount_value = UNSET
        else:
            discount_value = self.discount_value

        discount_amount = self.discount_amount

        shipping_discount = self.shipping_discount

        value_amount = self.value_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if effect is not UNSET:
            field_dict["effect"] = effect
        if discount_kind is not UNSET:
            field_dict["discountKind"] = discount_kind
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if shipping_discount is not UNSET:
            field_dict["shippingDiscount"] = shipping_discount
        if value_amount is not UNSET:
            field_dict["valueAmount"] = value_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_effect(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effect = _parse_effect(d.pop("effect", UNSET))


        def _parse_discount_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_kind = _parse_discount_kind(d.pop("discountKind", UNSET))


        def _parse_discount_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_value = _parse_discount_value(d.pop("discountValue", UNSET))


        discount_amount = d.pop("discountAmount", UNSET)

        shipping_discount = d.pop("shippingDiscount", UNSET)

        value_amount = d.pop("valueAmount", UNSET)

        order_voucher_dto = cls(
            code=code,
            effect=effect,
            discount_kind=discount_kind,
            discount_value=discount_value,
            discount_amount=discount_amount,
            shipping_discount=shipping_discount,
            value_amount=value_amount,
        )

        return order_voucher_dto

