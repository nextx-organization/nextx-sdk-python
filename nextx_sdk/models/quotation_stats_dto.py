from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="QuotationStatsDto")



@_attrs_define
class QuotationStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    draft: int | Unset = UNSET
    """ Số nháp """
    sent: int | Unset = UNSET
    """ Số đã gửi """
    accepted: int | Unset = UNSET
    """ Số bản ghi đã nhận """
    rejected: int | Unset = UNSET
    """ Số bị từ chối """
    total_value: float | Unset = UNSET
    """ Tổng giá trị, VND """
    accepted_value: float | Unset = UNSET
    """ Giá trị báo giá đã được đồng ý, VND """
    pending_value: float | Unset = UNSET
    """ Giá trị báo giá đang chờ khách trả lời, VND """
    acceptance_rate: float | Unset = UNSET
    """ Tỷ lệ khách đồng ý, % """
    conversion_rate: float | Unset = UNSET
    """ Tỷ lệ chuyển đổi, % """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        draft = self.draft

        sent = self.sent

        accepted = self.accepted

        rejected = self.rejected

        total_value = self.total_value

        accepted_value = self.accepted_value

        pending_value = self.pending_value

        acceptance_rate = self.acceptance_rate

        conversion_rate = self.conversion_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if draft is not UNSET:
            field_dict["draft"] = draft
        if sent is not UNSET:
            field_dict["sent"] = sent
        if accepted is not UNSET:
            field_dict["accepted"] = accepted
        if rejected is not UNSET:
            field_dict["rejected"] = rejected
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value
        if accepted_value is not UNSET:
            field_dict["acceptedValue"] = accepted_value
        if pending_value is not UNSET:
            field_dict["pendingValue"] = pending_value
        if acceptance_rate is not UNSET:
            field_dict["acceptanceRate"] = acceptance_rate
        if conversion_rate is not UNSET:
            field_dict["conversionRate"] = conversion_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        draft = d.pop("draft", UNSET)

        sent = d.pop("sent", UNSET)

        accepted = d.pop("accepted", UNSET)

        rejected = d.pop("rejected", UNSET)

        total_value = d.pop("totalValue", UNSET)

        accepted_value = d.pop("acceptedValue", UNSET)

        pending_value = d.pop("pendingValue", UNSET)

        acceptance_rate = d.pop("acceptanceRate", UNSET)

        conversion_rate = d.pop("conversionRate", UNSET)

        quotation_stats_dto = cls(
            total=total,
            draft=draft,
            sent=sent,
            accepted=accepted,
            rejected=rejected,
            total_value=total_value,
            accepted_value=accepted_value,
            pending_value=pending_value,
            acceptance_rate=acceptance_rate,
            conversion_rate=conversion_rate,
        )

        return quotation_stats_dto

