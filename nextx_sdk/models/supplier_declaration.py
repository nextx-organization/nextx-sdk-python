from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SupplierDeclaration")



@_attrs_define
class SupplierDeclaration:
    

    criterion_id: UUID | Unset = UNSET
    """ Id tiêu chí """
    value: float | None | Unset = UNSET
    """ Giá trị nhà cung cấp khai """
    passed: bool | None | Unset = UNSET
    """ `true` khi đạt """





    def to_dict(self) -> dict[str, Any]:
        criterion_id: str | Unset = UNSET
        if not isinstance(self.criterion_id, Unset):
            criterion_id = str(self.criterion_id)

        value: float | None | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        passed: bool | None | Unset
        if isinstance(self.passed, Unset):
            passed = UNSET
        else:
            passed = self.passed


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if criterion_id is not UNSET:
            field_dict["criterionId"] = criterion_id
        if value is not UNSET:
            field_dict["value"] = value
        if passed is not UNSET:
            field_dict["passed"] = passed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _criterion_id = d.pop("criterionId", UNSET)
        criterion_id: UUID | Unset
        if isinstance(_criterion_id,  Unset):
            criterion_id = UNSET
        else:
            criterion_id = UUID(_criterion_id)




        def _parse_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        value = _parse_value(d.pop("value", UNSET))


        def _parse_passed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        passed = _parse_passed(d.pop("passed", UNSET))


        supplier_declaration = cls(
            criterion_id=criterion_id,
            value=value,
            passed=passed,
        )

        return supplier_declaration

