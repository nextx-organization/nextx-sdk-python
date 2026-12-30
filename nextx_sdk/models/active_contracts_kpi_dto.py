from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ActiveContractsKpiDto")



@_attrs_define
class ActiveContractsKpiDto:
    

    active: int
    """ Số đang hoạt động """
    created_this_month: int
    """ Số tạo trong tháng """
    expired_this_month: int
    """ Số hết hạn trong tháng """





    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_this_month = self.created_this_month

        expired_this_month = self.expired_this_month


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "active": active,
            "createdThisMonth": created_this_month,
            "expiredThisMonth": expired_this_month,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        created_this_month = d.pop("createdThisMonth")

        expired_this_month = d.pop("expiredThisMonth")

        active_contracts_kpi_dto = cls(
            active=active,
            created_this_month=created_this_month,
            expired_this_month=expired_this_month,
        )

        return active_contracts_kpi_dto

