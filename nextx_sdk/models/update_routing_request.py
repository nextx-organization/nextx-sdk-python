from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.operation_spec import OperationSpec





T = TypeVar("T", bound="UpdateRoutingRequest")



@_attrs_define
class UpdateRoutingRequest:
    

    name: None | str
    """ Tên """
    base_qty: float
    """ Số lượng gốc của định mức """
    uom: None | str
    """ Đơn vị tính """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    operations: list[OperationSpec] | None | Unset = UNSET
    """ Các công đoạn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.operation_spec import OperationSpec # noqa: PLC0415
        name: None | str
        name = self.name

        base_qty = self.base_qty

        uom: None | str
        uom = self.uom

        is_default = self.is_default

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        operations: list[dict[str, Any]] | None | Unset
        if isinstance(self.operations, Unset):
            operations = UNSET
        elif isinstance(self.operations, list):
            operations = []
            for operations_type_0_item_data in self.operations:
                operations_type_0_item = operations_type_0_item_data.to_dict()
                operations.append(operations_type_0_item)


        else:
            operations = self.operations


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "baseQty": base_qty,
            "uom": uom,
        })
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if note is not UNSET:
            field_dict["note"] = note
        if operations is not UNSET:
            field_dict["operations"] = operations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.operation_spec import OperationSpec # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        base_qty = d.pop("baseQty")

        def _parse_uom(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        uom = _parse_uom(d.pop("uom"))


        is_default = d.pop("isDefault", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_operations(data: object) -> list[OperationSpec] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                operations_type_0 = []
                _operations_type_0 = data
                for operations_type_0_item_data in (_operations_type_0):
                    operations_type_0_item = OperationSpec.from_dict(operations_type_0_item_data)



                    operations_type_0.append(operations_type_0_item)

                return operations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OperationSpec] | None | Unset, data)

        operations = _parse_operations(d.pop("operations", UNSET))


        update_routing_request = cls(
            name=name,
            base_qty=base_qty,
            uom=uom,
            is_default=is_default,
            note=note,
            operations=operations,
        )

        return update_routing_request

