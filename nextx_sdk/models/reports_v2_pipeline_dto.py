from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pipeline_staff_row_dto import PipelineStaffRowDto
  from ..models.pipeline_stage_row_dto import PipelineStageRowDto
  from ..models.pipeline_summary_dto import PipelineSummaryDto





T = TypeVar("T", bound="ReportsV2PipelineDto")



@_attrs_define
class ReportsV2PipelineDto:
    

    summary: PipelineSummaryDto | Unset = UNSET
    stages: list[PipelineStageRowDto] | None | Unset = UNSET
    """ Các bước """
    by_staff: list[PipelineStaffRowDto] | None | Unset = UNSET
    """ Chia theo nhân viên """
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pipeline_staff_row_dto import PipelineStaffRowDto # noqa: PLC0415
        from ..models.pipeline_stage_row_dto import PipelineStageRowDto # noqa: PLC0415
        from ..models.pipeline_summary_dto import PipelineSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        stages: list[dict[str, Any]] | None | Unset
        if isinstance(self.stages, Unset):
            stages = UNSET
        elif isinstance(self.stages, list):
            stages = []
            for stages_type_0_item_data in self.stages:
                stages_type_0_item = stages_type_0_item_data.to_dict()
                stages.append(stages_type_0_item)


        else:
            stages = self.stages

        by_staff: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_staff, Unset):
            by_staff = UNSET
        elif isinstance(self.by_staff, list):
            by_staff = []
            for by_staff_type_0_item_data in self.by_staff:
                by_staff_type_0_item = by_staff_type_0_item_data.to_dict()
                by_staff.append(by_staff_type_0_item)


        else:
            by_staff = self.by_staff

        scope_restricted = self.scope_restricted

        metric_version: None | str | Unset
        if isinstance(self.metric_version, Unset):
            metric_version = UNSET
        else:
            metric_version = self.metric_version


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if summary is not UNSET:
            field_dict["summary"] = summary
        if stages is not UNSET:
            field_dict["stages"] = stages
        if by_staff is not UNSET:
            field_dict["byStaff"] = by_staff
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pipeline_staff_row_dto import PipelineStaffRowDto # noqa: PLC0415
        from ..models.pipeline_stage_row_dto import PipelineStageRowDto # noqa: PLC0415
        from ..models.pipeline_summary_dto import PipelineSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: PipelineSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = PipelineSummaryDto.from_dict(_summary)




        def _parse_stages(data: object) -> list[PipelineStageRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stages_type_0 = []
                _stages_type_0 = data
                for stages_type_0_item_data in (_stages_type_0):
                    stages_type_0_item = PipelineStageRowDto.from_dict(stages_type_0_item_data)



                    stages_type_0.append(stages_type_0_item)

                return stages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PipelineStageRowDto] | None | Unset, data)

        stages = _parse_stages(d.pop("stages", UNSET))


        def _parse_by_staff(data: object) -> list[PipelineStaffRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_staff_type_0 = []
                _by_staff_type_0 = data
                for by_staff_type_0_item_data in (_by_staff_type_0):
                    by_staff_type_0_item = PipelineStaffRowDto.from_dict(by_staff_type_0_item_data)



                    by_staff_type_0.append(by_staff_type_0_item)

                return by_staff_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PipelineStaffRowDto] | None | Unset, data)

        by_staff = _parse_by_staff(d.pop("byStaff", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        reports_v2_pipeline_dto = cls(
            summary=summary,
            stages=stages,
            by_staff=by_staff,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return reports_v2_pipeline_dto

