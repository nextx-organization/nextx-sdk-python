from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="RentalItemBenefitDto")



@_attrs_define
class RentalItemBenefitDto:
    

    rental_item_type_id: UUID
    """ Id loại đồ cho thuê """
    item_name: None | str
    """ Tên đồ cho thuê """
    free_quantity: int
    """ Số lượng miễn phí """





    def to_dict(self) -> dict[str, Any]:
        rental_item_type_id = str(self.rental_item_type_id)

        item_name: None | str
        item_name = self.item_name

        free_quantity = self.free_quantity


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "rentalItemTypeId": rental_item_type_id,
            "itemName": item_name,
            "freeQuantity": free_quantity,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rental_item_type_id = UUID(d.pop("rentalItemTypeId"))




        def _parse_item_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_name = _parse_item_name(d.pop("itemName"))


        free_quantity = d.pop("freeQuantity")

        rental_item_benefit_dto = cls(
            rental_item_type_id=rental_item_type_id,
            item_name=item_name,
            free_quantity=free_quantity,
        )

        return rental_item_benefit_dto

