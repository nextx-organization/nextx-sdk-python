from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OrderLineSnapshot")



@_attrs_define
class OrderLineSnapshot:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    variant_name: None | str | Unset = UNSET
    """ Tên biến thể """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    tax_rate: float | Unset = UNSET
    """ Thuế suất, % """
    tax_amount: float | Unset = UNSET
    """ Tiền thuế, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    is_gift: bool | Unset = UNSET
    """ Là hàng tặng """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        variant_name: None | str | Unset
        if isinstance(self.variant_name, Unset):
            variant_name = UNSET
        else:
            variant_name = self.variant_name

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        discount_amount = self.discount_amount

        tax_rate = self.tax_rate

        tax_amount = self.tax_amount

        total = self.total

        is_gift = self.is_gift

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if variant_name is not UNSET:
            field_dict["variantName"] = variant_name
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if total is not UNSET:
            field_dict["total"] = total
        if is_gift is not UNSET:
            field_dict["isGift"] = is_gift
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_variant_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_name = _parse_variant_name(d.pop("variantName", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        tax_rate = d.pop("taxRate", UNSET)

        tax_amount = d.pop("taxAmount", UNSET)

        total = d.pop("total", UNSET)

        is_gift = d.pop("isGift", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        order_line_snapshot = cls(
            product_id=product_id,
            variant_id=variant_id,
            sku=sku,
            product_name=product_name,
            variant_name=variant_name,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            discount_amount=discount_amount,
            tax_rate=tax_rate,
            tax_amount=tax_amount,
            total=total,
            is_gift=is_gift,
            note=note,
        )

        return order_line_snapshot

