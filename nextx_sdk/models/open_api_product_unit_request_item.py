from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpenApiProductUnitRequestItem")



@_attrs_define
class OpenApiProductUnitRequestItem:
    

    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    conversion: float | Unset = UNSET
    """ Một đơn vị này bằng bao nhiêu đơn vị cơ bản; lớn hơn 1 """
    price: float | None | Unset = UNSET
    """ Giá, VND """
    barcode: None | str | Unset = UNSET
    """ Mã vạch """





    def to_dict(self) -> dict[str, Any]:
        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        conversion = self.conversion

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
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if conversion is not UNSET:
            field_dict["conversion"] = conversion
        if price is not UNSET:
            field_dict["price"] = price
        if barcode is not UNSET:
            field_dict["barcode"] = barcode

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        conversion = d.pop("conversion", UNSET)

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


        open_api_product_unit_request_item = cls(
            unit_name=unit_name,
            conversion=conversion,
            price=price,
            barcode=barcode,
        )

        return open_api_product_unit_request_item

