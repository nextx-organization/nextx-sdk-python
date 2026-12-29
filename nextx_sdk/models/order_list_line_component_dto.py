from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderListLineComponentDto")



@_attrs_define
class OrderListLineComponentDto:
    

    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    variant_name: None | str | Unset = UNSET
    """ Tên biến thể """
    quantity: float | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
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

        quantity = self.quantity


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if variant_name is not UNSET:
            field_dict["variantName"] = variant_name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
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


        quantity = d.pop("quantity", UNSET)

        order_list_line_component_dto = cls(
            product_name=product_name,
            variant_name=variant_name,
            quantity=quantity,
        )

        return order_list_line_component_dto

