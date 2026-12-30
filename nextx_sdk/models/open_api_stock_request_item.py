from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpenApiStockRequestItem")



@_attrs_define
class OpenApiStockRequestItem:
    

    sku: None | str | Unset = UNSET
    """ Mã hàng """
    quantity: float | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        quantity = self.quantity


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if sku is not UNSET:
            field_dict["sku"] = sku
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        quantity = d.pop("quantity", UNSET)

        open_api_stock_request_item = cls(
            sku=sku,
            quantity=quantity,
        )

        return open_api_stock_request_item

