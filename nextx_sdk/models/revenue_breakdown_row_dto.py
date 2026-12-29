from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RevenueBreakdownRowDto")



@_attrs_define
class RevenueBreakdownRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    docs: int | Unset = UNSET
    customers: int | Unset = UNSET
    previous_amount: float | None | Unset = UNSET
    share: float | Unset = UNSET
    """ Tỷ trọng, % """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        amount = self.amount

        docs = self.docs

        customers = self.customers

        previous_amount: float | None | Unset
        if isinstance(self.previous_amount, Unset):
            previous_amount = UNSET
        else:
            previous_amount = self.previous_amount

        share = self.share


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if amount is not UNSET:
            field_dict["amount"] = amount
        if docs is not UNSET:
            field_dict["docs"] = docs
        if customers is not UNSET:
            field_dict["customers"] = customers
        if previous_amount is not UNSET:
            field_dict["previousAmount"] = previous_amount
        if share is not UNSET:
            field_dict["share"] = share

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        amount = d.pop("amount", UNSET)

        docs = d.pop("docs", UNSET)

        customers = d.pop("customers", UNSET)

        def _parse_previous_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        previous_amount = _parse_previous_amount(d.pop("previousAmount", UNSET))


        share = d.pop("share", UNSET)

        revenue_breakdown_row_dto = cls(
            key=key,
            label=label,
            amount=amount,
            docs=docs,
            customers=customers,
            previous_amount=previous_amount,
            share=share,
        )

        return revenue_breakdown_row_dto

