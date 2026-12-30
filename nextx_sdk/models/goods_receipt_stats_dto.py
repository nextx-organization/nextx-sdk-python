from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GoodsReceiptStatsDto")



@_attrs_define
class GoodsReceiptStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    draft: int | Unset = UNSET
    """ Số nháp """
    posted: int | Unset = UNSET
    """ Số đã ghi sổ """
    cancelled: int | Unset = UNSET
    """ Số đã huỷ """
    total_grand_value: float | Unset = UNSET
    """ Tổng giá trị phiếu nhập, VND """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        draft = self.draft

        posted = self.posted

        cancelled = self.cancelled

        total_grand_value = self.total_grand_value


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if draft is not UNSET:
            field_dict["draft"] = draft
        if posted is not UNSET:
            field_dict["posted"] = posted
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled
        if total_grand_value is not UNSET:
            field_dict["totalGrandValue"] = total_grand_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        draft = d.pop("draft", UNSET)

        posted = d.pop("posted", UNSET)

        cancelled = d.pop("cancelled", UNSET)

        total_grand_value = d.pop("totalGrandValue", UNSET)

        goods_receipt_stats_dto = cls(
            total=total,
            draft=draft,
            posted=posted,
            cancelled=cancelled,
            total_grand_value=total_grand_value,
        )

        return goods_receipt_stats_dto

