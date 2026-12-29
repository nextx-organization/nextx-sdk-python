from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FilterConditionDto")



@_attrs_define
class FilterConditionDto:
    

    field: None | str
    """ Trường dùng để lọc """
    operator: None | str
    """ Phép so sánh """
    value: Any | Unset = UNSET
    """ Giá trị """





    def to_dict(self) -> dict[str, Any]:
        field: None | str
        field = self.field

        operator: None | str
        operator = self.operator

        value = self.value


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "field": field,
            "operator": operator,
        })
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        field = _parse_field(d.pop("field"))


        def _parse_operator(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        operator = _parse_operator(d.pop("operator"))


        value = d.pop("value", UNSET)

        filter_condition_dto = cls(
            field=field,
            operator=operator,
            value=value,
        )

        return filter_condition_dto

