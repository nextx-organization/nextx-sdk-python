from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="KitComponentReturnLine")



@_attrs_define
class KitComponentReturnLine:
    

    order_item_component_id: UUID | Unset = UNSET
    """ Id thành phần trong dòng đơn """
    component_sku_id: UUID | Unset = UNSET
    """ Id mã hàng thành phần """
    quantity: float | Unset = UNSET
    """ Số lượng """
    refund_amount: float | Unset = UNSET
    """ Số tiền hoàn, VND """





    def to_dict(self) -> dict[str, Any]:
        order_item_component_id: str | Unset = UNSET
        if not isinstance(self.order_item_component_id, Unset):
            order_item_component_id = str(self.order_item_component_id)

        component_sku_id: str | Unset = UNSET
        if not isinstance(self.component_sku_id, Unset):
            component_sku_id = str(self.component_sku_id)

        quantity = self.quantity

        refund_amount = self.refund_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if order_item_component_id is not UNSET:
            field_dict["orderItemComponentId"] = order_item_component_id
        if component_sku_id is not UNSET:
            field_dict["componentSkuId"] = component_sku_id
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if refund_amount is not UNSET:
            field_dict["refundAmount"] = refund_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _order_item_component_id = d.pop("orderItemComponentId", UNSET)
        order_item_component_id: UUID | Unset
        if isinstance(_order_item_component_id,  Unset):
            order_item_component_id = UNSET
        else:
            order_item_component_id = UUID(_order_item_component_id)




        _component_sku_id = d.pop("componentSkuId", UNSET)
        component_sku_id: UUID | Unset
        if isinstance(_component_sku_id,  Unset):
            component_sku_id = UNSET
        else:
            component_sku_id = UUID(_component_sku_id)




        quantity = d.pop("quantity", UNSET)

        refund_amount = d.pop("refundAmount", UNSET)

        kit_component_return_line = cls(
            order_item_component_id=order_item_component_id,
            component_sku_id=component_sku_id,
            quantity=quantity,
            refund_amount=refund_amount,
        )

        return kit_component_return_line

