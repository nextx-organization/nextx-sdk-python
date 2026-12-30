from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OperationTool")



@_attrs_define
class OperationTool:
    

    tool_id: UUID | Unset = UNSET
    """ Id khuôn, dao hoặc đồ gá """
    qty: float | Unset = UNSET
    """ Số lượng """
    output_per_use: float | None | Unset = UNSET
    """ Một lượt dùng ra bao nhiêu sản phẩm """
    instead_of_id: None | Unset | UUID = UNSET
    """ Dùng thay cho khuôn có id này """





    def to_dict(self) -> dict[str, Any]:
        tool_id: str | Unset = UNSET
        if not isinstance(self.tool_id, Unset):
            tool_id = str(self.tool_id)

        qty = self.qty

        output_per_use: float | None | Unset
        if isinstance(self.output_per_use, Unset):
            output_per_use = UNSET
        else:
            output_per_use = self.output_per_use

        instead_of_id: None | str | Unset
        if isinstance(self.instead_of_id, Unset):
            instead_of_id = UNSET
        elif isinstance(self.instead_of_id, UUID):
            instead_of_id = str(self.instead_of_id)
        else:
            instead_of_id = self.instead_of_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if tool_id is not UNSET:
            field_dict["toolId"] = tool_id
        if qty is not UNSET:
            field_dict["qty"] = qty
        if output_per_use is not UNSET:
            field_dict["outputPerUse"] = output_per_use
        if instead_of_id is not UNSET:
            field_dict["insteadOfId"] = instead_of_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _tool_id = d.pop("toolId", UNSET)
        tool_id: UUID | Unset
        if isinstance(_tool_id,  Unset):
            tool_id = UNSET
        else:
            tool_id = UUID(_tool_id)




        qty = d.pop("qty", UNSET)

        def _parse_output_per_use(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        output_per_use = _parse_output_per_use(d.pop("outputPerUse", UNSET))


        def _parse_instead_of_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                instead_of_id_type_0 = UUID(data)



                return instead_of_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        instead_of_id = _parse_instead_of_id(d.pop("insteadOfId", UNSET))


        operation_tool = cls(
            tool_id=tool_id,
            qty=qty,
            output_per_use=output_per_use,
            instead_of_id=instead_of_id,
        )

        return operation_tool

