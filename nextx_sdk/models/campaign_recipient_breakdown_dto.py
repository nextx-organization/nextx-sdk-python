from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CampaignRecipientBreakdownDto")



@_attrs_define
class CampaignRecipientBreakdownDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    manual: int | Unset = UNSET
    """ Số người thêm tay """
    from_segment: int | Unset = UNSET
    """ Số người lấy từ nhóm khách """





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        manual = self.manual

        from_segment = self.from_segment


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if manual is not UNSET:
            field_dict["manual"] = manual
        if from_segment is not UNSET:
            field_dict["fromSegment"] = from_segment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        manual = d.pop("manual", UNSET)

        from_segment = d.pop("fromSegment", UNSET)

        campaign_recipient_breakdown_dto = cls(
            total=total,
            manual=manual,
            from_segment=from_segment,
        )

        return campaign_recipient_breakdown_dto

