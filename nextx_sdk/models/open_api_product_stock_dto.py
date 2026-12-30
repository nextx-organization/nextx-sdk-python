from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="OpenApiProductStockDto")



@_attrs_define
class OpenApiProductStockDto:
    

    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    on_hand: float | Unset = UNSET
    """ Tồn thực tế """
    available: float | Unset = UNSET
    """ Số người sẵn sàng nhận cuộc """





    def to_dict(self) -> dict[str, Any]:
        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        on_hand = self.on_hand

        available = self.available


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if on_hand is not UNSET:
            field_dict["onHand"] = on_hand
        if available is not UNSET:
            field_dict["available"] = available

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        on_hand = d.pop("onHand", UNSET)

        available = d.pop("available", UNSET)

        open_api_product_stock_dto = cls(
            branch_id=branch_id,
            on_hand=on_hand,
            available=available,
        )

        return open_api_product_stock_dto

