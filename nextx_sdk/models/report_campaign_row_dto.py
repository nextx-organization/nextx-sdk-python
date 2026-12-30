from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ReportCampaignRowDto")



@_attrs_define
class ReportCampaignRowDto:
    

    campaign_id: UUID | Unset = UNSET
    """ Id chiến dịch """
    name: None | str | Unset = UNSET
    """ Tên """
    opportunity_count: int | Unset = UNSET
    """ Số cơ hội bán hàng """
    won_count: int | Unset = UNSET
    """ Số cơ hội thắng """
    revenue: float | Unset = UNSET
    """ Doanh thu, VND """
    sent: int | Unset = UNSET
    """ Số đã gửi """
    opened: int | Unset = UNSET
    """ Số lượt mở """
    clicked: int | Unset = UNSET
    """ Số lượt bấm """





    def to_dict(self) -> dict[str, Any]:
        campaign_id: str | Unset = UNSET
        if not isinstance(self.campaign_id, Unset):
            campaign_id = str(self.campaign_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        opportunity_count = self.opportunity_count

        won_count = self.won_count

        revenue = self.revenue

        sent = self.sent

        opened = self.opened

        clicked = self.clicked


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if campaign_id is not UNSET:
            field_dict["campaignId"] = campaign_id
        if name is not UNSET:
            field_dict["name"] = name
        if opportunity_count is not UNSET:
            field_dict["opportunityCount"] = opportunity_count
        if won_count is not UNSET:
            field_dict["wonCount"] = won_count
        if revenue is not UNSET:
            field_dict["revenue"] = revenue
        if sent is not UNSET:
            field_dict["sent"] = sent
        if opened is not UNSET:
            field_dict["opened"] = opened
        if clicked is not UNSET:
            field_dict["clicked"] = clicked

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _campaign_id = d.pop("campaignId", UNSET)
        campaign_id: UUID | Unset
        if isinstance(_campaign_id,  Unset):
            campaign_id = UNSET
        else:
            campaign_id = UUID(_campaign_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        opportunity_count = d.pop("opportunityCount", UNSET)

        won_count = d.pop("wonCount", UNSET)

        revenue = d.pop("revenue", UNSET)

        sent = d.pop("sent", UNSET)

        opened = d.pop("opened", UNSET)

        clicked = d.pop("clicked", UNSET)

        report_campaign_row_dto = cls(
            campaign_id=campaign_id,
            name=name,
            opportunity_count=opportunity_count,
            won_count=won_count,
            revenue=revenue,
            sent=sent,
            opened=opened,
            clicked=clicked,
        )

        return report_campaign_row_dto

