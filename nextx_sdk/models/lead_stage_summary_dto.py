from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LeadStageSummaryDto")



@_attrs_define
class LeadStageSummaryDto:
    

    leads: int | Unset = UNSET
    """ Số lead """
    prev_leads: int | None | Unset = UNSET
    """ Số lead kỳ trước """
    unassigned: int | Unset = UNSET
    """ `true` chỉ lấy mục chưa có người phụ trách """
    no_stage: int | Unset = UNSET
    """ Số chưa phân bước """





    def to_dict(self) -> dict[str, Any]:
        leads = self.leads

        prev_leads: int | None | Unset
        if isinstance(self.prev_leads, Unset):
            prev_leads = UNSET
        else:
            prev_leads = self.prev_leads

        unassigned = self.unassigned

        no_stage = self.no_stage


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if leads is not UNSET:
            field_dict["leads"] = leads
        if prev_leads is not UNSET:
            field_dict["prevLeads"] = prev_leads
        if unassigned is not UNSET:
            field_dict["unassigned"] = unassigned
        if no_stage is not UNSET:
            field_dict["noStage"] = no_stage

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        leads = d.pop("leads", UNSET)

        def _parse_prev_leads(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        prev_leads = _parse_prev_leads(d.pop("prevLeads", UNSET))


        unassigned = d.pop("unassigned", UNSET)

        no_stage = d.pop("noStage", UNSET)

        lead_stage_summary_dto = cls(
            leads=leads,
            prev_leads=prev_leads,
            unassigned=unassigned,
            no_stage=no_stage,
        )

        return lead_stage_summary_dto

