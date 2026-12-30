from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DeliverOrderResult")



@_attrs_define
class DeliverOrderResult:
    

    delivery_id: UUID | Unset = UNSET
    """ Id phiếu giao """
    delivery_code: None | str | Unset = UNSET
    """ Mã phiếu giao """
    van_session_id: UUID | Unset = UNSET
    """ Id phiên xe """
    delivery_employee_id: UUID | Unset = UNSET
    """ Id nhân viên giao hàng """
    session_created: bool | Unset = UNSET
    """ Đã tạo phiên xe mới """
    already_assigned: bool | Unset = UNSET
    """ Đã được giao trước đó """





    def to_dict(self) -> dict[str, Any]:
        delivery_id: str | Unset = UNSET
        if not isinstance(self.delivery_id, Unset):
            delivery_id = str(self.delivery_id)

        delivery_code: None | str | Unset
        if isinstance(self.delivery_code, Unset):
            delivery_code = UNSET
        else:
            delivery_code = self.delivery_code

        van_session_id: str | Unset = UNSET
        if not isinstance(self.van_session_id, Unset):
            van_session_id = str(self.van_session_id)

        delivery_employee_id: str | Unset = UNSET
        if not isinstance(self.delivery_employee_id, Unset):
            delivery_employee_id = str(self.delivery_employee_id)

        session_created = self.session_created

        already_assigned = self.already_assigned


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if delivery_id is not UNSET:
            field_dict["deliveryId"] = delivery_id
        if delivery_code is not UNSET:
            field_dict["deliveryCode"] = delivery_code
        if van_session_id is not UNSET:
            field_dict["vanSessionId"] = van_session_id
        if delivery_employee_id is not UNSET:
            field_dict["deliveryEmployeeId"] = delivery_employee_id
        if session_created is not UNSET:
            field_dict["sessionCreated"] = session_created
        if already_assigned is not UNSET:
            field_dict["alreadyAssigned"] = already_assigned

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _delivery_id = d.pop("deliveryId", UNSET)
        delivery_id: UUID | Unset
        if isinstance(_delivery_id,  Unset):
            delivery_id = UNSET
        else:
            delivery_id = UUID(_delivery_id)




        def _parse_delivery_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_code = _parse_delivery_code(d.pop("deliveryCode", UNSET))


        _van_session_id = d.pop("vanSessionId", UNSET)
        van_session_id: UUID | Unset
        if isinstance(_van_session_id,  Unset):
            van_session_id = UNSET
        else:
            van_session_id = UUID(_van_session_id)




        _delivery_employee_id = d.pop("deliveryEmployeeId", UNSET)
        delivery_employee_id: UUID | Unset
        if isinstance(_delivery_employee_id,  Unset):
            delivery_employee_id = UNSET
        else:
            delivery_employee_id = UUID(_delivery_employee_id)




        session_created = d.pop("sessionCreated", UNSET)

        already_assigned = d.pop("alreadyAssigned", UNSET)

        deliver_order_result = cls(
            delivery_id=delivery_id,
            delivery_code=delivery_code,
            van_session_id=van_session_id,
            delivery_employee_id=delivery_employee_id,
            session_created=session_created,
            already_assigned=already_assigned,
        )

        return deliver_order_result

