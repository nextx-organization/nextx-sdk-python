from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ToolUsedForDto")



@_attrs_define
class ToolUsedForDto:
    

    routing_id: UUID | Unset = UNSET
    """ Id quy trình công đoạn """
    routing_code: None | str | Unset = UNSET
    """ Mã quy trình sản xuất """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    operation_no: int | Unset = UNSET
    """ Số thứ tự công đoạn """
    operation_name: None | str | Unset = UNSET
    """ Tên công đoạn """





    def to_dict(self) -> dict[str, Any]:
        routing_id: str | Unset = UNSET
        if not isinstance(self.routing_id, Unset):
            routing_id = str(self.routing_id)

        routing_code: None | str | Unset
        if isinstance(self.routing_code, Unset):
            routing_code = UNSET
        else:
            routing_code = self.routing_code

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        operation_no = self.operation_no

        operation_name: None | str | Unset
        if isinstance(self.operation_name, Unset):
            operation_name = UNSET
        else:
            operation_name = self.operation_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if routing_id is not UNSET:
            field_dict["routingId"] = routing_id
        if routing_code is not UNSET:
            field_dict["routingCode"] = routing_code
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no
        if operation_name is not UNSET:
            field_dict["operationName"] = operation_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _routing_id = d.pop("routingId", UNSET)
        routing_id: UUID | Unset
        if isinstance(_routing_id,  Unset):
            routing_id = UNSET
        else:
            routing_id = UUID(_routing_id)




        def _parse_routing_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        routing_code = _parse_routing_code(d.pop("routingCode", UNSET))


        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        operation_no = d.pop("operationNo", UNSET)

        def _parse_operation_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        operation_name = _parse_operation_name(d.pop("operationName", UNSET))


        tool_used_for_dto = cls(
            routing_id=routing_id,
            routing_code=routing_code,
            product_id=product_id,
            variant_id=variant_id,
            operation_no=operation_no,
            operation_name=operation_name,
        )

        return tool_used_for_dto

