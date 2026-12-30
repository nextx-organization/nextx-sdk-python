from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ExpiringWarningDaysDto")



@_attrs_define
class ExpiringWarningDaysDto:
    

    expiring_warning_days: int





    def to_dict(self) -> dict[str, Any]:
        expiring_warning_days = self.expiring_warning_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "expiringWarningDays": expiring_warning_days,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expiring_warning_days = d.pop("expiringWarningDays")

        expiring_warning_days_dto = cls(
            expiring_warning_days=expiring_warning_days,
        )

        return expiring_warning_days_dto

