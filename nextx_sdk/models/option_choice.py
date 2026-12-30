from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OptionChoice")



@_attrs_define
class OptionChoice:
    

    name: None | str | Unset = UNSET
    """ Tên """
    price: float | Unset = UNSET
    """ Giá, VND """
    sales_product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm trong Bán hàng """





    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        price = self.price

        sales_product_id: None | str | Unset
        if isinstance(self.sales_product_id, Unset):
            sales_product_id = UNSET
        elif isinstance(self.sales_product_id, UUID):
            sales_product_id = str(self.sales_product_id)
        else:
            sales_product_id = self.sales_product_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if price is not UNSET:
            field_dict["price"] = price
        if sales_product_id is not UNSET:
            field_dict["salesProductId"] = sales_product_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        price = d.pop("price", UNSET)

        def _parse_sales_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sales_product_id_type_0 = UUID(data)



                return sales_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sales_product_id = _parse_sales_product_id(d.pop("salesProductId", UNSET))


        option_choice = cls(
            name=name,
            price=price,
            sales_product_id=sales_product_id,
        )

        return option_choice

