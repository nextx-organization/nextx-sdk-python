from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="CatalogStockDto")



@_attrs_define
class CatalogStockDto:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    quantity_on_hand: int | Unset = UNSET
    """ Tồn thực tế """
    quantity_reserved: int | Unset = UNSET
    """ Số đã giữ cho đơn """





    def to_dict(self) -> dict[str, Any]:
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        quantity_on_hand = self.quantity_on_hand

        quantity_reserved = self.quantity_reserved


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if quantity_on_hand is not UNSET:
            field_dict["quantityOnHand"] = quantity_on_hand
        if quantity_reserved is not UNSET:
            field_dict["quantityReserved"] = quantity_reserved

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




        quantity_on_hand = d.pop("quantityOnHand", UNSET)

        quantity_reserved = d.pop("quantityReserved", UNSET)

        catalog_stock_dto = cls(
            product_id=product_id,
            quantity_on_hand=quantity_on_hand,
            quantity_reserved=quantity_reserved,
        )

        return catalog_stock_dto

