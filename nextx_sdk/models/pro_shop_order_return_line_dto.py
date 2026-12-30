from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProShopOrderReturnLineDto")



@_attrs_define
class ProShopOrderReturnLineDto:
    

    item_id: UUID | Unset = UNSET
    """ Id dòng hàng trong hoá đơn """
    kind: None | str | Unset = UNSET
    """ Loại dòng: `PRODUCT` sản phẩm, `SERVICE` dịch vụ """
    name: None | str | Unset = UNSET
    """ Tên """
    quantity: int | Unset = UNSET
    """ Số lượng """
    amount: int | Unset = UNSET
    """ Số tiền, VND """





    def to_dict(self) -> dict[str, Any]:
        item_id: str | Unset = UNSET
        if not isinstance(self.item_id, Unset):
            item_id = str(self.item_id)

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        quantity = self.quantity

        amount = self.amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _item_id = d.pop("itemId", UNSET)
        item_id: UUID | Unset
        if isinstance(_item_id,  Unset):
            item_id = UNSET
        else:
            item_id = UUID(_item_id)




        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        quantity = d.pop("quantity", UNSET)

        amount = d.pop("amount", UNSET)

        pro_shop_order_return_line_dto = cls(
            item_id=item_id,
            kind=kind,
            name=name,
            quantity=quantity,
            amount=amount,
        )

        return pro_shop_order_return_line_dto

