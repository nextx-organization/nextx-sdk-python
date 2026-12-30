from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="ReturnLotEntry")



@_attrs_define
class ReturnLotEntry:
    

    lot_id: UUID | Unset = UNSET
    """ Id lô hàng """
    quantity: float | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        lot_id: str | Unset = UNSET
        if not isinstance(self.lot_id, Unset):
            lot_id = str(self.lot_id)

        quantity = self.quantity


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _lot_id = d.pop("lotId", UNSET)
        lot_id: UUID | Unset
        if isinstance(_lot_id,  Unset):
            lot_id = UNSET
        else:
            lot_id = UUID(_lot_id)




        quantity = d.pop("quantity", UNSET)

        return_lot_entry = cls(
            lot_id=lot_id,
            quantity=quantity,
        )

        return return_lot_entry

