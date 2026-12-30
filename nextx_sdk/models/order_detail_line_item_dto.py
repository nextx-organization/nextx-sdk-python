from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderDetailLineItemDto")



@_attrs_define
class OrderDetailLineItemDto:
    

    product_id: None | str | Unset = UNSET
    """ Id sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    tax_rate: float | Unset = UNSET
    """ Thuế suất, % """
    tax_amount: float | Unset = UNSET
    """ Tiền thuế, VND """
    line_total: float | Unset = UNSET
    """ Thành tiền, VND """





    def to_dict(self) -> dict[str, Any]:
        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        else:
            product_id = self.product_id

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        discount_amount = self.discount_amount

        subtotal = self.subtotal

        tax_rate = self.tax_rate

        tax_amount = self.tax_amount

        line_total = self.line_total


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if sku is not UNSET:
            field_dict["sku"] = sku
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if line_total is not UNSET:
            field_dict["lineTotal"] = line_total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_product_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_id = _parse_product_id(d.pop("productId", UNSET))


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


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

        subtotal = d.pop("subtotal", UNSET)

        tax_rate = d.pop("taxRate", UNSET)

        tax_amount = d.pop("taxAmount", UNSET)

        line_total = d.pop("lineTotal", UNSET)

        order_detail_line_item_dto = cls(
            product_id=product_id,
            product_name=product_name,
            sku=sku,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            discount_amount=discount_amount,
            subtotal=subtotal,
            tax_rate=tax_rate,
            tax_amount=tax_amount,
            line_total=line_total,
        )

        return order_detail_line_item_dto

