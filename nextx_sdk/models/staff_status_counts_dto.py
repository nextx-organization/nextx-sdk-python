from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="StaffStatusCountsDto")



@_attrs_define
class StaffStatusCountsDto:
    

    working: int
    suspended: int
    terminated: int
    total: int
    """ Tổng cộng """





    def to_dict(self) -> dict[str, Any]:
        working = self.working

        suspended = self.suspended

        terminated = self.terminated

        total = self.total


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "working": working,
            "suspended": suspended,
            "terminated": terminated,
            "total": total,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        working = d.pop("working")

        suspended = d.pop("suspended")

        terminated = d.pop("terminated")

        total = d.pop("total")

        staff_status_counts_dto = cls(
            working=working,
            suspended=suspended,
            terminated=terminated,
            total=total,
        )

        return staff_status_counts_dto

