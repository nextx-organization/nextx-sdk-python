from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CheckInActiveRentalDto")



@_attrs_define
class CheckInActiveRentalDto:
    

    rental_id: UUID
    """ Id lượt thuê """
    item_quantity: int
    """ Số món """
    outstanding_quantity: int
    """ Số chưa trả """
    is_partially_returned: bool
    """ Đã trả một phần """
    locker_number: None | str | Unset = UNSET
    """ Số tủ """
    items_summary: None | str | Unset = UNSET
    """ Tóm tắt các món """





    def to_dict(self) -> dict[str, Any]:
        rental_id = str(self.rental_id)

        item_quantity = self.item_quantity

        outstanding_quantity = self.outstanding_quantity

        is_partially_returned = self.is_partially_returned

        locker_number: None | str | Unset
        if isinstance(self.locker_number, Unset):
            locker_number = UNSET
        else:
            locker_number = self.locker_number

        items_summary: None | str | Unset
        if isinstance(self.items_summary, Unset):
            items_summary = UNSET
        else:
            items_summary = self.items_summary


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "rentalId": rental_id,
            "itemQuantity": item_quantity,
            "outstandingQuantity": outstanding_quantity,
            "isPartiallyReturned": is_partially_returned,
        })
        if locker_number is not UNSET:
            field_dict["lockerNumber"] = locker_number
        if items_summary is not UNSET:
            field_dict["itemsSummary"] = items_summary

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rental_id = UUID(d.pop("rentalId"))




        item_quantity = d.pop("itemQuantity")

        outstanding_quantity = d.pop("outstandingQuantity")

        is_partially_returned = d.pop("isPartiallyReturned")

        def _parse_locker_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locker_number = _parse_locker_number(d.pop("lockerNumber", UNSET))


        def _parse_items_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        items_summary = _parse_items_summary(d.pop("itemsSummary", UNSET))


        check_in_active_rental_dto = cls(
            rental_id=rental_id,
            item_quantity=item_quantity,
            outstanding_quantity=outstanding_quantity,
            is_partially_returned=is_partially_returned,
            locker_number=locker_number,
            items_summary=items_summary,
        )

        return check_in_active_rental_dto

