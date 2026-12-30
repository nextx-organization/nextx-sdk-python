from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ExpiringBucketsKpiDto")



@_attrs_define
class ExpiringBucketsKpiDto:
    

    day7: int
    """ Trong 7 ngày """
    day14: int
    """ Trong 14 ngày """
    day30: int
    """ Trong 30 ngày """





    def to_dict(self) -> dict[str, Any]:
        day7 = self.day7

        day14 = self.day14

        day30 = self.day30


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "day7": day7,
            "day14": day14,
            "day30": day30,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day7 = d.pop("day7")

        day14 = d.pop("day14")

        day30 = d.pop("day30")

        expiring_buckets_kpi_dto = cls(
            day7=day7,
            day14=day14,
            day30=day30,
        )

        return expiring_buckets_kpi_dto

