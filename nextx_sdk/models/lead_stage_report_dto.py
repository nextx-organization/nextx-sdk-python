from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lead_lifecycle_dto import LeadLifecycleDto
  from ..models.lead_notes_dto import LeadNotesDto
  from ..models.lead_stage_changes_dto import LeadStageChangesDto
  from ..models.lead_stage_dto import LeadStageDto
  from ..models.lead_stage_staff_row_dto import LeadStageStaffRowDto
  from ..models.lead_stage_summary_dto import LeadStageSummaryDto





T = TypeVar("T", bound="LeadStageReportDto")



@_attrs_define
class LeadStageReportDto:
    

    summary: LeadStageSummaryDto | Unset = UNSET
    has_stages: bool | Unset = UNSET
    """ Có chia bước """
    stages: list[LeadStageDto] | None | Unset = UNSET
    """ Các bước """
    staff: list[LeadStageStaffRowDto] | None | Unset = UNSET
    """ Nhân viên """
    lifecycle: list[LeadLifecycleDto] | None | Unset = UNSET
    """ Chặng của khách, ví dụ `Lead`, `Mql`, `Sql` """
    notes: LeadNotesDto | Unset = UNSET
    stage_changes: LeadStageChangesDto | Unset = UNSET
    basis: None | str | Unset = UNSET
    """ Tập khách được đếm: `created` tạo trong kỳ (mặc định), `interacted` có tương tác trong kỳ """
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_lifecycle_dto import LeadLifecycleDto # noqa: PLC0415
        from ..models.lead_notes_dto import LeadNotesDto # noqa: PLC0415
        from ..models.lead_stage_changes_dto import LeadStageChangesDto # noqa: PLC0415
        from ..models.lead_stage_dto import LeadStageDto # noqa: PLC0415
        from ..models.lead_stage_staff_row_dto import LeadStageStaffRowDto # noqa: PLC0415
        from ..models.lead_stage_summary_dto import LeadStageSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        has_stages = self.has_stages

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

        staff: list[dict[str, Any]] | None | Unset
        if isinstance(self.staff, Unset):
            staff = UNSET
        elif isinstance(self.staff, list):
            staff = []
            for staff_type_0_item_data in self.staff:
                staff_type_0_item = staff_type_0_item_data.to_dict()
                staff.append(staff_type_0_item)


        else:
            staff = self.staff

        lifecycle: list[dict[str, Any]] | None | Unset
        if isinstance(self.lifecycle, Unset):
            lifecycle = UNSET
        elif isinstance(self.lifecycle, list):
            lifecycle = []
            for lifecycle_type_0_item_data in self.lifecycle:
                lifecycle_type_0_item = lifecycle_type_0_item_data.to_dict()
                lifecycle.append(lifecycle_type_0_item)


        else:
            lifecycle = self.lifecycle

        notes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notes, Unset):
            notes = self.notes.to_dict()

        stage_changes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stage_changes, Unset):
            stage_changes = self.stage_changes.to_dict()

        basis: None | str | Unset
        if isinstance(self.basis, Unset):
            basis = UNSET
        else:
            basis = self.basis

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
        if has_stages is not UNSET:
            field_dict["hasStages"] = has_stages
        if stages is not UNSET:
            field_dict["stages"] = stages
        if staff is not UNSET:
            field_dict["staff"] = staff
        if lifecycle is not UNSET:
            field_dict["lifecycle"] = lifecycle
        if notes is not UNSET:
            field_dict["notes"] = notes
        if stage_changes is not UNSET:
            field_dict["stageChanges"] = stage_changes
        if basis is not UNSET:
            field_dict["basis"] = basis
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_lifecycle_dto import LeadLifecycleDto # noqa: PLC0415
        from ..models.lead_notes_dto import LeadNotesDto # noqa: PLC0415
        from ..models.lead_stage_changes_dto import LeadStageChangesDto # noqa: PLC0415
        from ..models.lead_stage_dto import LeadStageDto # noqa: PLC0415
        from ..models.lead_stage_staff_row_dto import LeadStageStaffRowDto # noqa: PLC0415
        from ..models.lead_stage_summary_dto import LeadStageSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: LeadStageSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = LeadStageSummaryDto.from_dict(_summary)




        has_stages = d.pop("hasStages", UNSET)

        def _parse_stages(data: object) -> list[LeadStageDto] | None | Unset:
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
                    stages_type_0_item = LeadStageDto.from_dict(stages_type_0_item_data)



                    stages_type_0.append(stages_type_0_item)

                return stages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadStageDto] | None | Unset, data)

        stages = _parse_stages(d.pop("stages", UNSET))


        def _parse_staff(data: object) -> list[LeadStageStaffRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                staff_type_0 = []
                _staff_type_0 = data
                for staff_type_0_item_data in (_staff_type_0):
                    staff_type_0_item = LeadStageStaffRowDto.from_dict(staff_type_0_item_data)



                    staff_type_0.append(staff_type_0_item)

                return staff_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadStageStaffRowDto] | None | Unset, data)

        staff = _parse_staff(d.pop("staff", UNSET))


        def _parse_lifecycle(data: object) -> list[LeadLifecycleDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lifecycle_type_0 = []
                _lifecycle_type_0 = data
                for lifecycle_type_0_item_data in (_lifecycle_type_0):
                    lifecycle_type_0_item = LeadLifecycleDto.from_dict(lifecycle_type_0_item_data)



                    lifecycle_type_0.append(lifecycle_type_0_item)

                return lifecycle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadLifecycleDto] | None | Unset, data)

        lifecycle = _parse_lifecycle(d.pop("lifecycle", UNSET))


        _notes = d.pop("notes", UNSET)
        notes: LeadNotesDto | Unset
        if isinstance(_notes,  Unset):
            notes = UNSET
        else:
            notes = LeadNotesDto.from_dict(_notes)




        _stage_changes = d.pop("stageChanges", UNSET)
        stage_changes: LeadStageChangesDto | Unset
        if isinstance(_stage_changes,  Unset):
            stage_changes = UNSET
        else:
            stage_changes = LeadStageChangesDto.from_dict(_stage_changes)




        def _parse_basis(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        basis = _parse_basis(d.pop("basis", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        lead_stage_report_dto = cls(
            summary=summary,
            has_stages=has_stages,
            stages=stages,
            staff=staff,
            lifecycle=lifecycle,
            notes=notes,
            stage_changes=stage_changes,
            basis=basis,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return lead_stage_report_dto

