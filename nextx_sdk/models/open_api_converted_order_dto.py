from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OpenApiConvertedOrderDto")



@_attrs_define
class OpenApiConvertedOrderDto:
    

    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    status: None | str | Unset = UNSET
    """ Trạng thái """





    def to_dict(self) -> dict[str, Any]:
        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _order_id = d.pop("orderId", UNSET)
        order_id: UUID | Unset
        if isinstance(_order_id,  Unset):
            order_id = UNSET
        else:
            order_id = UUID(_order_id)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        open_api_converted_order_dto = cls(
            order_id=order_id,
            order_code=order_code,
            status=status,
        )

        return open_api_converted_order_dto

