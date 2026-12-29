from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PaymentSaleAllocationDto")



@_attrs_define
class PaymentSaleAllocationDto:
    

    staff_id: UUID
    """ Id nhân viên """
    percent: float
    """ Tỷ lệ, % """
    staff_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    staff_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    role: None | str | Unset = UNSET
    """ Vai trò """





    def to_dict(self) -> dict[str, Any]:
        staff_id = str(self.staff_id)

        percent = self.percent

        staff_name: None | str | Unset
        if isinstance(self.staff_name, Unset):
            staff_name = UNSET
        else:
            staff_name = self.staff_name

        staff_code: None | str | Unset
        if isinstance(self.staff_code, Unset):
            staff_code = UNSET
        else:
            staff_code = self.staff_code

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "staffId": staff_id,
            "percent": percent,
        })
        if staff_name is not UNSET:
            field_dict["staffName"] = staff_name
        if staff_code is not UNSET:
            field_dict["staffCode"] = staff_code
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        staff_id = UUID(d.pop("staffId"))




        percent = d.pop("percent")

        def _parse_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        staff_name = _parse_staff_name(d.pop("staffName", UNSET))


        def _parse_staff_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        staff_code = _parse_staff_code(d.pop("staffCode", UNSET))


        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))


        payment_sale_allocation_dto = cls(
            staff_id=staff_id,
            percent=percent,
            staff_name=staff_name,
            staff_code=staff_code,
            role=role,
        )

        return payment_sale_allocation_dto

