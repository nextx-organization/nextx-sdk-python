from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.open_api_product_unit_request_item import OpenApiProductUnitRequestItem





T = TypeVar("T", bound="OpenApiProductRequestItem")



@_attrs_define
class OpenApiProductRequestItem:
    

    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    price: float | None | Unset = UNSET
    """ Giá, VND """
    cost_price: float | None | Unset = UNSET
    """ Giá vốn, VND """
    barcode: None | str | Unset = UNSET
    """ Mã vạch """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    vat_rate: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    price_includes_vat: bool | None | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    units: list[OpenApiProductUnitRequestItem] | None | Unset = UNSET
    """ Các đơn vị tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_product_unit_request_item import OpenApiProductUnitRequestItem # noqa: PLC0415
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

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        cost_price: float | None | Unset
        if isinstance(self.cost_price, Unset):
            cost_price = UNSET
        else:
            cost_price = self.cost_price

        barcode: None | str | Unset
        if isinstance(self.barcode, Unset):
            barcode = UNSET
        else:
            barcode = self.barcode

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        category_name: None | str | Unset
        if isinstance(self.category_name, Unset):
            category_name = UNSET
        else:
            category_name = self.category_name

        vat_rate: float | None | Unset
        if isinstance(self.vat_rate, Unset):
            vat_rate = UNSET
        else:
            vat_rate = self.vat_rate

        price_includes_vat: bool | None | Unset
        if isinstance(self.price_includes_vat, Unset):
            price_includes_vat = UNSET
        else:
            price_includes_vat = self.price_includes_vat

        units: list[dict[str, Any]] | None | Unset
        if isinstance(self.units, Unset):
            units = UNSET
        elif isinstance(self.units, list):
            units = []
            for units_type_0_item_data in self.units:
                units_type_0_item = units_type_0_item_data.to_dict()
                units.append(units_type_0_item)


        else:
            units = self.units


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if price is not UNSET:
            field_dict["price"] = price
        if cost_price is not UNSET:
            field_dict["costPrice"] = cost_price
        if barcode is not UNSET:
            field_dict["barcode"] = barcode
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if vat_rate is not UNSET:
            field_dict["vatRate"] = vat_rate
        if price_includes_vat is not UNSET:
            field_dict["priceIncludesVat"] = price_includes_vat
        if units is not UNSET:
            field_dict["units"] = units

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_product_unit_request_item import OpenApiProductUnitRequestItem # noqa: PLC0415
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


        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        def _parse_cost_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_price = _parse_cost_price(d.pop("costPrice", UNSET))


        def _parse_barcode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        barcode = _parse_barcode(d.pop("barcode", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        def _parse_category_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_name = _parse_category_name(d.pop("categoryName", UNSET))


        def _parse_vat_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_rate = _parse_vat_rate(d.pop("vatRate", UNSET))


        def _parse_price_includes_vat(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        price_includes_vat = _parse_price_includes_vat(d.pop("priceIncludesVat", UNSET))


        def _parse_units(data: object) -> list[OpenApiProductUnitRequestItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                units_type_0 = []
                _units_type_0 = data
                for units_type_0_item_data in (_units_type_0):
                    units_type_0_item = OpenApiProductUnitRequestItem.from_dict(units_type_0_item_data)



                    units_type_0.append(units_type_0_item)

                return units_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiProductUnitRequestItem] | None | Unset, data)

        units = _parse_units(d.pop("units", UNSET))


        open_api_product_request_item = cls(
            code=code,
            name=name,
            price=price,
            cost_price=cost_price,
            barcode=barcode,
            unit_name=unit_name,
            category_name=category_name,
            vat_rate=vat_rate,
            price_includes_vat=price_includes_vat,
            units=units,
        )

        return open_api_product_request_item

