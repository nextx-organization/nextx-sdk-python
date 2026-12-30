from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="FlashSaleProductDto")



@_attrs_define
class FlashSaleProductDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    flash_price: float | Unset = UNSET
    """ Giá bán chớp nhoáng, VND """
    original_price: float | None | Unset = UNSET
    """ Giá gốc, VND """
    quantity_limit: int | None | Unset = UNSET
    """ Số lượng tối đa """
    quantity_sold: int | Unset = UNSET
    """ Số đã bán """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    product_code: None | str | Unset = UNSET
    """ Mã sản phẩm """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        flash_price = self.flash_price

        original_price: float | None | Unset
        if isinstance(self.original_price, Unset):
            original_price = UNSET
        else:
            original_price = self.original_price

        quantity_limit: int | None | Unset
        if isinstance(self.quantity_limit, Unset):
            quantity_limit = UNSET
        else:
            quantity_limit = self.quantity_limit

        quantity_sold = self.quantity_sold

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        product_code: None | str | Unset
        if isinstance(self.product_code, Unset):
            product_code = UNSET
        else:
            product_code = self.product_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if flash_price is not UNSET:
            field_dict["flashPrice"] = flash_price
        if original_price is not UNSET:
            field_dict["originalPrice"] = original_price
        if quantity_limit is not UNSET:
            field_dict["quantityLimit"] = quantity_limit
        if quantity_sold is not UNSET:
            field_dict["quantitySold"] = quantity_sold
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if product_code is not UNSET:
            field_dict["productCode"] = product_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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


        flash_price = d.pop("flashPrice", UNSET)

        def _parse_original_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        original_price = _parse_original_price(d.pop("originalPrice", UNSET))


        def _parse_quantity_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quantity_limit = _parse_quantity_limit(d.pop("quantityLimit", UNSET))


        quantity_sold = d.pop("quantitySold", UNSET)

        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_product_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_code = _parse_product_code(d.pop("productCode", UNSET))


        flash_sale_product_dto = cls(
            id=id,
            product_id=product_id,
            variant_id=variant_id,
            flash_price=flash_price,
            original_price=original_price,
            quantity_limit=quantity_limit,
            quantity_sold=quantity_sold,
            product_name=product_name,
            product_code=product_code,
        )

        return flash_sale_product_dto

