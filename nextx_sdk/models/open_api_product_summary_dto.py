from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="OpenApiProductSummaryDto")



@_attrs_define
class OpenApiProductSummaryDto:
    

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
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    tracking_type: None | str | Unset = UNSET
    """ Cách quản lý tồn, ví dụ `STANDARD` thường, `LOT` theo lô, `SERVICE` dịch vụ """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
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

        tracking_type: None | str | Unset
        if isinstance(self.tracking_type, Unset):
            tracking_type = UNSET
        else:
            tracking_type = self.tracking_type

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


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
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if tracking_type is not UNSET:
            field_dict["trackingType"] = tracking_type
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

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


        def _parse_tracking_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_type = _parse_tracking_type(d.pop("trackingType", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        open_api_product_summary_dto = cls(
            product_id=product_id,
            code=code,
            name=name,
            status=status,
            barcode=barcode,
            price=price,
            cost_price=cost_price,
            vat_rate=vat_rate,
            price_includes_vat=price_includes_vat,
            unit_name=unit_name,
            category_name=category_name,
            tracking_type=tracking_type,
            updated_at=updated_at,
        )

        return open_api_product_summary_dto

