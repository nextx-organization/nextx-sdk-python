from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ContractCodeConfigDto")



@_attrs_define
class ContractCodeConfigDto:
    

    template: None | str | Unset = UNSET
    prefix: None | str | Unset = UNSET
    padding: int | Unset = UNSET
    counter: int | Unset = UNSET
    next_preview: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        template: None | str | Unset
        if isinstance(self.template, Unset):
            template = UNSET
        else:
            template = self.template

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        padding = self.padding

        counter = self.counter

        next_preview: None | str | Unset
        if isinstance(self.next_preview, Unset):
            next_preview = UNSET
        else:
            next_preview = self.next_preview


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if template is not UNSET:
            field_dict["template"] = template
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if padding is not UNSET:
            field_dict["padding"] = padding
        if counter is not UNSET:
            field_dict["counter"] = counter
        if next_preview is not UNSET:
            field_dict["nextPreview"] = next_preview

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        template = _parse_template(d.pop("template", UNSET))


        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("prefix", UNSET))


        padding = d.pop("padding", UNSET)

        counter = d.pop("counter", UNSET)

        def _parse_next_preview(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_preview = _parse_next_preview(d.pop("nextPreview", UNSET))


        contract_code_config_dto = cls(
            template=template,
            prefix=prefix,
            padding=padding,
            counter=counter,
            next_preview=next_preview,
        )

        return contract_code_config_dto

