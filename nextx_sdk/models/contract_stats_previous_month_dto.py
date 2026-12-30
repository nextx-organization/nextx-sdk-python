from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ContractStatsPreviousMonthDto")



@_attrs_define
class ContractStatsPreviousMonthDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    total_draft: int | Unset = UNSET
    """ Số nháp """
    total_active: int | Unset = UNSET
    """ Số đang hiệu lực """
    total_cancelled: int | Unset = UNSET
    """ Số đã huỷ """
    total_active_value: float | Unset = UNSET
    """ Tổng giá trị hợp đồng đang hiệu lực, VND """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        total_draft = self.total_draft

        total_active = self.total_active

        total_cancelled = self.total_cancelled

        total_active_value = self.total_active_value


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if total_draft is not UNSET:
            field_dict["totalDraft"] = total_draft
        if total_active is not UNSET:
            field_dict["totalActive"] = total_active
        if total_cancelled is not UNSET:
            field_dict["totalCancelled"] = total_cancelled
        if total_active_value is not UNSET:
            field_dict["totalActiveValue"] = total_active_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        total_draft = d.pop("totalDraft", UNSET)

        total_active = d.pop("totalActive", UNSET)

        total_cancelled = d.pop("totalCancelled", UNSET)

        total_active_value = d.pop("totalActiveValue", UNSET)

        contract_stats_previous_month_dto = cls(
            total=total,
            total_draft=total_draft,
            total_active=total_active,
            total_cancelled=total_cancelled,
            total_active_value=total_active_value,
        )

        return contract_stats_previous_month_dto

