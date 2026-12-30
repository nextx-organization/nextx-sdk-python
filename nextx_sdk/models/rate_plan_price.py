from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="RatePlanPrice")



@_attrs_define
class RatePlanPrice:
    

    kind_id: UUID | Unset = UNSET
    """ Id loại phòng """
    price: float | Unset = UNSET
    """ Giá, VND """





    def to_dict(self) -> dict[str, Any]:
        kind_id: str | Unset = UNSET
        if not isinstance(self.kind_id, Unset):
            kind_id = str(self.kind_id)

        price = self.price


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kind_id is not UNSET:
            field_dict["kindId"] = kind_id
        if price is not UNSET:
            field_dict["price"] = price

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind_id = d.pop("kindId", UNSET)
        kind_id: UUID | Unset
        if isinstance(_kind_id,  Unset):
            kind_id = UNSET
        else:
            kind_id = UUID(_kind_id)




        price = d.pop("price", UNSET)

        rate_plan_price = cls(
            kind_id=kind_id,
            price=price,
        )

        return rate_plan_price

