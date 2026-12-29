from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StockAlertItemDto")



@_attrs_define
class StockAlertItemDto:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    on_hand: float | Unset = UNSET
    """ Tồn thực tế """
    reserved: float | Unset = UNSET
    """ Số đã giữ """
    available: float | Unset = UNSET
    """ Số người sẵn sàng nhận cuộc """
    min_stock_level: float | None | Unset = UNSET
    """ Tồn tối thiểu """
    max_stock_level: float | None | Unset = UNSET
    """ Tồn tối đa """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    need_qty: float | Unset = UNSET
    """ Số cần nhập thêm """
    category_id: None | Unset | UUID = UNSET
    """ Id danh mục """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """





    def to_dict(self) -> dict[str, Any]:
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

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

        on_hand = self.on_hand

        reserved = self.reserved

        available = self.available

        min_stock_level: float | None | Unset
        if isinstance(self.min_stock_level, Unset):
            min_stock_level = UNSET
        else:
            min_stock_level = self.min_stock_level

        max_stock_level: float | None | Unset
        if isinstance(self.max_stock_level, Unset):
            max_stock_level = UNSET
        else:
            max_stock_level = self.max_stock_level

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        need_qty = self.need_qty

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        elif isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id

        category_name: None | str | Unset
        if isinstance(self.category_name, Unset):
            category_name = UNSET
        else:
            category_name = self.category_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if on_hand is not UNSET:
            field_dict["onHand"] = on_hand
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if available is not UNSET:
            field_dict["available"] = available
        if min_stock_level is not UNSET:
            field_dict["minStockLevel"] = min_stock_level
        if max_stock_level is not UNSET:
            field_dict["maxStockLevel"] = max_stock_level
        if status is not UNSET:
            field_dict["status"] = status
        if need_qty is not UNSET:
            field_dict["needQty"] = need_qty
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name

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


        on_hand = d.pop("onHand", UNSET)

        reserved = d.pop("reserved", UNSET)

        available = d.pop("available", UNSET)

        def _parse_min_stock_level(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_stock_level = _parse_min_stock_level(d.pop("minStockLevel", UNSET))


        def _parse_max_stock_level(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_stock_level = _parse_max_stock_level(d.pop("maxStockLevel", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        need_qty = d.pop("needQty", UNSET)

        def _parse_category_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_id_type_0 = UUID(data)



                return category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        category_id = _parse_category_id(d.pop("categoryId", UNSET))


        def _parse_category_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_name = _parse_category_name(d.pop("categoryName", UNSET))


        stock_alert_item_dto = cls(
            product_id=product_id,
            sku=sku,
            product_name=product_name,
            on_hand=on_hand,
            reserved=reserved,
            available=available,
            min_stock_level=min_stock_level,
            max_stock_level=max_stock_level,
            status=status,
            need_qty=need_qty,
            category_id=category_id,
            category_name=category_name,
        )

        return stock_alert_item_dto

