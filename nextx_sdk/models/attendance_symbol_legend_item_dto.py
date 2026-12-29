from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AttendanceSymbolLegendItemDto")



@_attrs_define
class AttendanceSymbolLegendItemDto:
    

    code: None | str | Unset = UNSET
    """ Mã """
    name_vi: None | str | Unset = UNSET
    name_en: None | str | Unset = UNSET
    """ Tên tiếng Anh """





    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name_vi: None | str | Unset
        if isinstance(self.name_vi, Unset):
            name_vi = UNSET
        else:
            name_vi = self.name_vi

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if name_vi is not UNSET:
            field_dict["nameVi"] = name_vi
        if name_en is not UNSET:
            field_dict["nameEn"] = name_en

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name_vi(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_vi = _parse_name_vi(d.pop("nameVi", UNSET))


        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("nameEn", UNSET))


        attendance_symbol_legend_item_dto = cls(
            code=code,
            name_vi=name_vi,
            name_en=name_en,
        )

        return attendance_symbol_legend_item_dto

