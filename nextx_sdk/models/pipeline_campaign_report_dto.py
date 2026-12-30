from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.crm_report_kpi_dto import CrmReportKpiDto
  from ..models.report_campaign_row_dto import ReportCampaignRowDto
  from ..models.report_funnel_stage_dto import ReportFunnelStageDto
  from ..models.report_pivot_row_dto import ReportPivotRowDto





T = TypeVar("T", bound="PipelineCampaignReportDto")



@_attrs_define
class PipelineCampaignReportDto:
    

    kpis: CrmReportKpiDto | Unset = UNSET
    funnel: list[ReportFunnelStageDto] | None | Unset = UNSET
    """ Phễu theo giai đoạn """
    pivot: list[ReportPivotRowDto] | None | Unset = UNSET
    """ Bảng chia theo cách đã chọn """
    campaigns: list[ReportCampaignRowDto] | None | Unset = UNSET
    """ Kết quả theo chiến dịch """





    def to_dict(self) -> dict[str, Any]:
        from ..models.crm_report_kpi_dto import CrmReportKpiDto # noqa: PLC0415
        from ..models.report_campaign_row_dto import ReportCampaignRowDto # noqa: PLC0415
        from ..models.report_funnel_stage_dto import ReportFunnelStageDto # noqa: PLC0415
        from ..models.report_pivot_row_dto import ReportPivotRowDto # noqa: PLC0415
        kpis: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpis, Unset):
            kpis = self.kpis.to_dict()

        funnel: list[dict[str, Any]] | None | Unset
        if isinstance(self.funnel, Unset):
            funnel = UNSET
        elif isinstance(self.funnel, list):
            funnel = []
            for funnel_type_0_item_data in self.funnel:
                funnel_type_0_item = funnel_type_0_item_data.to_dict()
                funnel.append(funnel_type_0_item)


        else:
            funnel = self.funnel

        pivot: list[dict[str, Any]] | None | Unset
        if isinstance(self.pivot, Unset):
            pivot = UNSET
        elif isinstance(self.pivot, list):
            pivot = []
            for pivot_type_0_item_data in self.pivot:
                pivot_type_0_item = pivot_type_0_item_data.to_dict()
                pivot.append(pivot_type_0_item)


        else:
            pivot = self.pivot

        campaigns: list[dict[str, Any]] | None | Unset
        if isinstance(self.campaigns, Unset):
            campaigns = UNSET
        elif isinstance(self.campaigns, list):
            campaigns = []
            for campaigns_type_0_item_data in self.campaigns:
                campaigns_type_0_item = campaigns_type_0_item_data.to_dict()
                campaigns.append(campaigns_type_0_item)


        else:
            campaigns = self.campaigns


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kpis is not UNSET:
            field_dict["kpis"] = kpis
        if funnel is not UNSET:
            field_dict["funnel"] = funnel
        if pivot is not UNSET:
            field_dict["pivot"] = pivot
        if campaigns is not UNSET:
            field_dict["campaigns"] = campaigns

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.crm_report_kpi_dto import CrmReportKpiDto # noqa: PLC0415
        from ..models.report_campaign_row_dto import ReportCampaignRowDto # noqa: PLC0415
        from ..models.report_funnel_stage_dto import ReportFunnelStageDto # noqa: PLC0415
        from ..models.report_pivot_row_dto import ReportPivotRowDto # noqa: PLC0415
        d = dict(src_dict)
        _kpis = d.pop("kpis", UNSET)
        kpis: CrmReportKpiDto | Unset
        if isinstance(_kpis,  Unset):
            kpis = UNSET
        else:
            kpis = CrmReportKpiDto.from_dict(_kpis)




        def _parse_funnel(data: object) -> list[ReportFunnelStageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                funnel_type_0 = []
                _funnel_type_0 = data
                for funnel_type_0_item_data in (_funnel_type_0):
                    funnel_type_0_item = ReportFunnelStageDto.from_dict(funnel_type_0_item_data)



                    funnel_type_0.append(funnel_type_0_item)

                return funnel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportFunnelStageDto] | None | Unset, data)

        funnel = _parse_funnel(d.pop("funnel", UNSET))


        def _parse_pivot(data: object) -> list[ReportPivotRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pivot_type_0 = []
                _pivot_type_0 = data
                for pivot_type_0_item_data in (_pivot_type_0):
                    pivot_type_0_item = ReportPivotRowDto.from_dict(pivot_type_0_item_data)



                    pivot_type_0.append(pivot_type_0_item)

                return pivot_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportPivotRowDto] | None | Unset, data)

        pivot = _parse_pivot(d.pop("pivot", UNSET))


        def _parse_campaigns(data: object) -> list[ReportCampaignRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                campaigns_type_0 = []
                _campaigns_type_0 = data
                for campaigns_type_0_item_data in (_campaigns_type_0):
                    campaigns_type_0_item = ReportCampaignRowDto.from_dict(campaigns_type_0_item_data)



                    campaigns_type_0.append(campaigns_type_0_item)

                return campaigns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportCampaignRowDto] | None | Unset, data)

        campaigns = _parse_campaigns(d.pop("campaigns", UNSET))


        pipeline_campaign_report_dto = cls(
            kpis=kpis,
            funnel=funnel,
            pivot=pivot,
            campaigns=campaigns,
        )

        return pipeline_campaign_report_dto

