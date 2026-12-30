from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.filter_condition_operator import check_filter_condition_operator
from ..models.filter_condition_operator import FilterConditionOperator
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FilterCondition")



@_attrs_define
class FilterCondition:
    

    field_id: None | str
    """ Id cột """
    operator: FilterConditionOperator
    """ Phép so sánh """
    value: Any | Unset = UNSET
    """ Giá trị """





    def to_dict(self) -> dict[str, Any]:
        field_id: None | str
        field_id = self.field_id

        operator: str = self.operator

        value = self.value


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fieldId": field_id,
            "operator": operator,
        })
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_field_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        field_id = _parse_field_id(d.pop("fieldId"))


        operator = check_filter_condition_operator(d.pop("operator"))




        value = d.pop("value", UNSET)

        filter_condition = cls(
            field_id=field_id,
            operator=operator,
            value=value,
        )

        return filter_condition

