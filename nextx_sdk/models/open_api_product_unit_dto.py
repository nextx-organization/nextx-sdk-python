from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpenApiProductUnitDto")



@_attrs_define
class OpenApiProductUnitDto:
    

    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    conversion: float | Unset = UNSET
    """ Một đơn vị này bằng bao nhiêu đơn vị cơ bản; lớn hơn 1 """
    is_base: bool | Unset = UNSET
    """ Là đơn vị cơ bản """
    price: float | None | Unset = UNSET
    """ Giá, VND """
    barcode: None | str | Unset = UNSET
    """ Mã vạch """





    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        conversion = self.conversion

        is_base = self.is_base

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        barcode: None | str | Unset
        if isinstance(self.barcode, Unset):
            barcode = UNSET
        else:
            barcode = self.barcode


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if conversion is not UNSET:
            field_dict["conversion"] = conversion
        if is_base is not UNSET:
            field_dict["isBase"] = is_base
        if price is not UNSET:
            field_dict["price"] = price
        if barcode is not UNSET:
            field_dict["barcode"] = barcode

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


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        conversion = d.pop("conversion", UNSET)

        is_base = d.pop("isBase", UNSET)

        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        def _parse_barcode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        barcode = _parse_barcode(d.pop("barcode", UNSET))


        open_api_product_unit_dto = cls(
            code=code,
            name=name,
            conversion=conversion,
            is_base=is_base,
            price=price,
            barcode=barcode,
        )

        return open_api_product_unit_dto

