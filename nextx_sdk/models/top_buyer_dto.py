from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TopBuyerDto")



@_attrs_define
class TopBuyerDto:
    

    buyer_name: None | str | Unset = UNSET
    """ Tên người mua """
    count: int | Unset = UNSET
    """ Số lượng """
    amount: float | Unset = UNSET
    """ Số tiền, VND """





    def to_dict(self) -> dict[str, Any]:
        buyer_name: None | str | Unset
        if isinstance(self.buyer_name, Unset):
            buyer_name = UNSET
        else:
            buyer_name = self.buyer_name

        count = self.count

        amount = self.amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name
        if count is not UNSET:
            field_dict["count"] = count
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_buyer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buyer_name = _parse_buyer_name(d.pop("buyerName", UNSET))


        count = d.pop("count", UNSET)

        amount = d.pop("amount", UNSET)

        top_buyer_dto = cls(
            buyer_name=buyer_name,
            count=count,
            amount=amount,
        )

        return top_buyer_dto

