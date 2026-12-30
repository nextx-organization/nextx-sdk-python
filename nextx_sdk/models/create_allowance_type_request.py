from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_allowance_type_request_apply_method import check_create_allowance_type_request_apply_method
from ..models.create_allowance_type_request_apply_method import CreateAllowanceTypeRequestApplyMethod
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateAllowanceTypeRequest")



@_attrs_define
class CreateAllowanceTypeRequest:
    

    code: None | str
    """ Mã """
    name: None | str
    """ Tên """
    description: None | str | Unset = UNSET
    """ Mô tả """
    include_in_ot_base: bool | Unset = UNSET
    """ Tính vào mức nền khi tính tăng ca """
    apply_method: CreateAllowanceTypeRequestApplyMethod | Unset = UNSET
    """ Cách tính: `FIXED_PER_PERIOD` cố định theo kỳ, `PRO_RATED_BY_WORKDAYS` theo ngày công """





    def to_dict(self) -> dict[str, Any]:
        code: None | str
        code = self.code

        name: None | str
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        include_in_ot_base = self.include_in_ot_base

        apply_method: str | Unset = UNSET
        if not isinstance(self.apply_method, Unset):
            apply_method = self.apply_method



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "code": code,
            "name": name,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if include_in_ot_base is not UNSET:
            field_dict["includeInOtBase"] = include_in_ot_base
        if apply_method is not UNSET:
            field_dict["applyMethod"] = apply_method

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        include_in_ot_base = d.pop("includeInOtBase", UNSET)

        _apply_method = d.pop("applyMethod", UNSET)
        apply_method: CreateAllowanceTypeRequestApplyMethod | Unset
        if isinstance(_apply_method,  Unset):
            apply_method = UNSET
        else:
            apply_method = check_create_allowance_type_request_apply_method(_apply_method)




        create_allowance_type_request = cls(
            code=code,
            name=name,
            description=description,
            include_in_ot_base=include_in_ot_base,
            apply_method=apply_method,
        )

        return create_allowance_type_request

