from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.allowance_type_dto_apply_method import AllowanceTypeDtoApplyMethod
from ..models.allowance_type_dto_apply_method import check_allowance_type_dto_apply_method
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="AllowanceTypeDto")



@_attrs_define
class AllowanceTypeDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    description: None | str | Unset = UNSET
    """ Mô tả """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    include_in_ot_base: bool | Unset = UNSET
    """ Tính vào mức nền khi tính tăng ca """
    apply_method: AllowanceTypeDtoApplyMethod | Unset = UNSET
    """ Cách tính: `FIXED_PER_PERIOD` cố định theo kỳ, `PRO_RATED_BY_WORKDAYS` theo ngày công """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_active = self.is_active

        include_in_ot_base = self.include_in_ot_base

        apply_method: str | Unset = UNSET
        if not isinstance(self.apply_method, Unset):
            apply_method = self.apply_method



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if include_in_ot_base is not UNSET:
            field_dict["includeInOtBase"] = include_in_ot_base
        if apply_method is not UNSET:
            field_dict["applyMethod"] = apply_method

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        is_active = d.pop("isActive", UNSET)

        include_in_ot_base = d.pop("includeInOtBase", UNSET)

        _apply_method = d.pop("applyMethod", UNSET)
        apply_method: AllowanceTypeDtoApplyMethod | Unset
        if isinstance(_apply_method,  Unset):
            apply_method = UNSET
        else:
            apply_method = check_allowance_type_dto_apply_method(_apply_method)




        allowance_type_dto = cls(
            id=id,
            code=code,
            name=name,
            description=description,
            is_active=is_active,
            include_in_ot_base=include_in_ot_base,
            apply_method=apply_method,
        )

        return allowance_type_dto

