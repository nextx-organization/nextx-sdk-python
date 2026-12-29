from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CustomerBaseRowDto")



@_attrs_define
class CustomerBaseRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    share: float | Unset = UNSET
    """ Tỷ trọng, % """
    active: int | Unset = UNSET
    """ Số đang hoạt động """
    cash_in: float | Unset = UNSET
    avg_cash_per_contact: float | Unset = UNSET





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

        contacts = self.contacts

        share = self.share

        active = self.active

        cash_in = self.cash_in

        avg_cash_per_contact = self.avg_cash_per_contact


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if share is not UNSET:
            field_dict["share"] = share
        if active is not UNSET:
            field_dict["active"] = active
        if cash_in is not UNSET:
            field_dict["cashIn"] = cash_in
        if avg_cash_per_contact is not UNSET:
            field_dict["avgCashPerContact"] = avg_cash_per_contact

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


        contacts = d.pop("contacts", UNSET)

        share = d.pop("share", UNSET)

        active = d.pop("active", UNSET)

        cash_in = d.pop("cashIn", UNSET)

        avg_cash_per_contact = d.pop("avgCashPerContact", UNSET)

        customer_base_row_dto = cls(
            key=key,
            label=label,
            contacts=contacts,
            share=share,
            active=active,
            cash_in=cash_in,
            avg_cash_per_contact=avg_cash_per_contact,
        )

        return customer_base_row_dto

