from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PackageRentalBenefitDto")



@_attrs_define
class PackageRentalBenefitDto:
    

    type_: None | str
    """ Loại """
    quantity: int
    """ Số lượng """
    locker_type_id: None | Unset | UUID = UNSET
    """ Id loại tủ """
    locker_type_name: None | str | Unset = UNSET
    """ Tên loại tủ """
    rental_item_type_id: None | Unset | UUID = UNSET
    """ Id loại đồ cho thuê """
    rental_item_type_name: None | str | Unset = UNSET
    """ Tên loại đồ cho thuê """
    months: int | None | Unset = UNSET
    """ Các tháng """





    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        type_ = self.type_

        quantity = self.quantity

        locker_type_id: None | str | Unset
        if isinstance(self.locker_type_id, Unset):
            locker_type_id = UNSET
        elif isinstance(self.locker_type_id, UUID):
            locker_type_id = str(self.locker_type_id)
        else:
            locker_type_id = self.locker_type_id

        locker_type_name: None | str | Unset
        if isinstance(self.locker_type_name, Unset):
            locker_type_name = UNSET
        else:
            locker_type_name = self.locker_type_name

        rental_item_type_id: None | str | Unset
        if isinstance(self.rental_item_type_id, Unset):
            rental_item_type_id = UNSET
        elif isinstance(self.rental_item_type_id, UUID):
            rental_item_type_id = str(self.rental_item_type_id)
        else:
            rental_item_type_id = self.rental_item_type_id

        rental_item_type_name: None | str | Unset
        if isinstance(self.rental_item_type_name, Unset):
            rental_item_type_name = UNSET
        else:
            rental_item_type_name = self.rental_item_type_name

        months: int | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        else:
            months = self.months


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "type": type_,
            "quantity": quantity,
        })
        if locker_type_id is not UNSET:
            field_dict["lockerTypeId"] = locker_type_id
        if locker_type_name is not UNSET:
            field_dict["lockerTypeName"] = locker_type_name
        if rental_item_type_id is not UNSET:
            field_dict["rentalItemTypeId"] = rental_item_type_id
        if rental_item_type_name is not UNSET:
            field_dict["rentalItemTypeName"] = rental_item_type_name
        if months is not UNSET:
            field_dict["months"] = months

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))


        quantity = d.pop("quantity")

        def _parse_locker_type_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                locker_type_id_type_0 = UUID(data)



                return locker_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        locker_type_id = _parse_locker_type_id(d.pop("lockerTypeId", UNSET))


        def _parse_locker_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locker_type_name = _parse_locker_type_name(d.pop("lockerTypeName", UNSET))


        def _parse_rental_item_type_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rental_item_type_id_type_0 = UUID(data)



                return rental_item_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        rental_item_type_id = _parse_rental_item_type_id(d.pop("rentalItemTypeId", UNSET))


        def _parse_rental_item_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rental_item_type_name = _parse_rental_item_type_name(d.pop("rentalItemTypeName", UNSET))


        def _parse_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        months = _parse_months(d.pop("months", UNSET))


        package_rental_benefit_dto = cls(
            type_=type_,
            quantity=quantity,
            locker_type_id=locker_type_id,
            locker_type_name=locker_type_name,
            rental_item_type_id=rental_item_type_id,
            rental_item_type_name=rental_item_type_name,
            months=months,
        )

        return package_rental_benefit_dto

