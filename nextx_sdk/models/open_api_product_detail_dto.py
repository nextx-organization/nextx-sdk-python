from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.open_api_product_stock_dto import OpenApiProductStockDto
  from ..models.open_api_product_unit_dto import OpenApiProductUnitDto





T = TypeVar("T", bound="OpenApiProductDetailDto")



@_attrs_define
class OpenApiProductDetailDto:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    barcode: None | str | Unset = UNSET
    """ Mã vạch """
    price: float | Unset = UNSET
    """ Giá, VND """
    cost_price: float | Unset = UNSET
    """ Giá vốn, VND """
    vat_rate: float | Unset = UNSET
    """ Thuế suất GTGT, % """
    price_includes_vat: bool | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    tracking_type: None | str | Unset = UNSET
    """ Cách quản lý tồn, ví dụ `STANDARD` thường, `LOT` theo lô, `SERVICE` dịch vụ """
    units: list[OpenApiProductUnitDto] | None | Unset = UNSET
    """ Các đơn vị tính """
    stock: list[OpenApiProductStockDto] | None | Unset = UNSET
    """ Tồn theo chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_product_stock_dto import OpenApiProductStockDto # noqa: PLC0415
        from ..models.open_api_product_unit_dto import OpenApiProductUnitDto # noqa: PLC0415
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        barcode: None | str | Unset
        if isinstance(self.barcode, Unset):
            barcode = UNSET
        else:
            barcode = self.barcode

        price = self.price

        cost_price = self.cost_price

        vat_rate = self.vat_rate

        price_includes_vat = self.price_includes_vat

        tracking_type: None | str | Unset
        if isinstance(self.tracking_type, Unset):
            tracking_type = UNSET
        else:
            tracking_type = self.tracking_type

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

        stock: list[dict[str, Any]] | None | Unset
        if isinstance(self.stock, Unset):
            stock = UNSET
        elif isinstance(self.stock, list):
            stock = []
            for stock_type_0_item_data in self.stock:
                stock_type_0_item = stock_type_0_item_data.to_dict()
                stock.append(stock_type_0_item)


        else:
            stock = self.stock


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if barcode is not UNSET:
            field_dict["barcode"] = barcode
        if price is not UNSET:
            field_dict["price"] = price
        if cost_price is not UNSET:
            field_dict["costPrice"] = cost_price
        if vat_rate is not UNSET:
            field_dict["vatRate"] = vat_rate
        if price_includes_vat is not UNSET:
            field_dict["priceIncludesVat"] = price_includes_vat
        if tracking_type is not UNSET:
            field_dict["trackingType"] = tracking_type
        if units is not UNSET:
            field_dict["units"] = units
        if stock is not UNSET:
            field_dict["stock"] = stock

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_product_stock_dto import OpenApiProductStockDto # noqa: PLC0415
        from ..models.open_api_product_unit_dto import OpenApiProductUnitDto # noqa: PLC0415
        d = dict(src_dict)
        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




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


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_barcode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        barcode = _parse_barcode(d.pop("barcode", UNSET))


        price = d.pop("price", UNSET)

        cost_price = d.pop("costPrice", UNSET)

        vat_rate = d.pop("vatRate", UNSET)

        price_includes_vat = d.pop("priceIncludesVat", UNSET)

        def _parse_tracking_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_type = _parse_tracking_type(d.pop("trackingType", UNSET))


        def _parse_units(data: object) -> list[OpenApiProductUnitDto] | None | Unset:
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
                    units_type_0_item = OpenApiProductUnitDto.from_dict(units_type_0_item_data)



                    units_type_0.append(units_type_0_item)

                return units_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiProductUnitDto] | None | Unset, data)

        units = _parse_units(d.pop("units", UNSET))


        def _parse_stock(data: object) -> list[OpenApiProductStockDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stock_type_0 = []
                _stock_type_0 = data
                for stock_type_0_item_data in (_stock_type_0):
                    stock_type_0_item = OpenApiProductStockDto.from_dict(stock_type_0_item_data)



                    stock_type_0.append(stock_type_0_item)

                return stock_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiProductStockDto] | None | Unset, data)

        stock = _parse_stock(d.pop("stock", UNSET))


        open_api_product_detail_dto = cls(
            product_id=product_id,
            code=code,
            name=name,
            status=status,
            barcode=barcode,
            price=price,
            cost_price=cost_price,
            vat_rate=vat_rate,
            price_includes_vat=price_includes_vat,
            tracking_type=tracking_type,
            units=units,
            stock=stock,
        )

        return open_api_product_detail_dto

