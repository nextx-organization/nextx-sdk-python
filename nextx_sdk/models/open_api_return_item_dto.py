from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpenApiReturnItemDto")



@_attrs_define
class OpenApiReturnItemDto:
    

    sku: None | str | Unset = UNSET
    """ Mã hàng """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """





    def to_dict(self) -> dict[str, Any]:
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

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        subtotal = self.subtotal


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if sku is not UNSET:
            field_dict["sku"] = sku
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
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


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        open_api_return_item_dto = cls(
            sku=sku,
            product_name=product_name,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            subtotal=subtotal,
        )

        return open_api_return_item_dto

