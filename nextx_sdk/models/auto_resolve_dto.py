from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AutoResolveDto")



@_attrs_define
class AutoResolveDto:
    

    hours: int | Unset = UNSET
    is_default: bool | Unset = UNSET
    """ Là mặc định """





    def to_dict(self) -> dict[str, Any]:
        hours = self.hours

        is_default = self.is_default


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if hours is not UNSET:
            field_dict["hours"] = hours
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hours = d.pop("hours", UNSET)

        is_default = d.pop("isDefault", UNSET)

        auto_resolve_dto = cls(
            hours=hours,
            is_default=is_default,
        )

        return auto_resolve_dto

