from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="CustomFieldOptionDto")



@_attrs_define
class CustomFieldOptionDto:
    

    value: None | str
    """ Giá trị """
    label: None | str
    """ Nhãn hiển thị """





    def to_dict(self) -> dict[str, Any]:
        value: None | str
        value = self.value

        label: None | str
        label = self.label


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "value": value,
            "label": label,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))


        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        custom_field_option_dto = cls(
            value=value,
            label=label,
        )

        return custom_field_option_dto

