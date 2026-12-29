from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="OpenApiReturnItemRequest")



@_attrs_define
class OpenApiReturnItemRequest:
    

    sku: None | str
    """ Mã hàng """
    quantity: float
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        sku: None | str
        sku = self.sku

        quantity = self.quantity


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "sku": sku,
            "quantity": quantity,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sku = _parse_sku(d.pop("sku"))


        quantity = d.pop("quantity")

        open_api_return_item_request = cls(
            sku=sku,
            quantity=quantity,
        )

        return open_api_return_item_request

