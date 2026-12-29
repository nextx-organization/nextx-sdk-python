from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmployeeCodeConfigDto")



@_attrs_define
class EmployeeCodeConfigDto:
    

    prefix: None | str | Unset = UNSET
    padding: int | Unset = UNSET
    current_counter: int | Unset = UNSET
    next_preview: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        padding = self.padding

        current_counter = self.current_counter

        next_preview: None | str | Unset
        if isinstance(self.next_preview, Unset):
            next_preview = UNSET
        else:
            next_preview = self.next_preview


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if padding is not UNSET:
            field_dict["padding"] = padding
        if current_counter is not UNSET:
            field_dict["currentCounter"] = current_counter
        if next_preview is not UNSET:
            field_dict["nextPreview"] = next_preview

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("prefix", UNSET))


        padding = d.pop("padding", UNSET)

        current_counter = d.pop("currentCounter", UNSET)

        def _parse_next_preview(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_preview = _parse_next_preview(d.pop("nextPreview", UNSET))


        employee_code_config_dto = cls(
            prefix=prefix,
            padding=padding,
            current_counter=current_counter,
            next_preview=next_preview,
        )

        return employee_code_config_dto

