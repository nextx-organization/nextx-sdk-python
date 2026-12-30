from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ReturnSerialEntry")



@_attrs_define
class ReturnSerialEntry:
    

    serial_id: UUID | Unset = UNSET
    """ Id serial """
    serial: None | str | Unset = UNSET
    """ Số serial """
    condition: None | str | Unset = UNSET
    """ Điều kiện """
    sold_order_item_id: None | Unset | UUID = UNSET
    """ Id dòng đơn đã bán """





    def to_dict(self) -> dict[str, Any]:
        serial_id: str | Unset = UNSET
        if not isinstance(self.serial_id, Unset):
            serial_id = str(self.serial_id)

        serial: None | str | Unset
        if isinstance(self.serial, Unset):
            serial = UNSET
        else:
            serial = self.serial

        condition: None | str | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        sold_order_item_id: None | str | Unset
        if isinstance(self.sold_order_item_id, Unset):
            sold_order_item_id = UNSET
        elif isinstance(self.sold_order_item_id, UUID):
            sold_order_item_id = str(self.sold_order_item_id)
        else:
            sold_order_item_id = self.sold_order_item_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if serial_id is not UNSET:
            field_dict["serialId"] = serial_id
        if serial is not UNSET:
            field_dict["serial"] = serial
        if condition is not UNSET:
            field_dict["condition"] = condition
        if sold_order_item_id is not UNSET:
            field_dict["soldOrderItemId"] = sold_order_item_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _serial_id = d.pop("serialId", UNSET)
        serial_id: UUID | Unset
        if isinstance(_serial_id,  Unset):
            serial_id = UNSET
        else:
            serial_id = UUID(_serial_id)




        def _parse_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial = _parse_serial(d.pop("serial", UNSET))


        def _parse_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))


        def _parse_sold_order_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sold_order_item_id_type_0 = UUID(data)



                return sold_order_item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sold_order_item_id = _parse_sold_order_item_id(d.pop("soldOrderItemId", UNSET))


        return_serial_entry = cls(
            serial_id=serial_id,
            serial=serial,
            condition=condition,
            sold_order_item_id=sold_order_item_id,
        )

        return return_serial_entry

