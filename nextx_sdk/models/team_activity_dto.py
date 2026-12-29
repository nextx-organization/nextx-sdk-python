from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.heat_cell_dto import HeatCellDto
  from ..models.team_activity_row_dto import TeamActivityRowDto
  from ..models.team_activity_summary_dto import TeamActivitySummaryDto





T = TypeVar("T", bound="TeamActivityDto")



@_attrs_define
class TeamActivityDto:
    

    summary: TeamActivitySummaryDto | Unset = UNSET
    rows: list[TeamActivityRowDto] | None | Unset = UNSET
    """ Các dòng """
    heatmap: list[HeatCellDto] | None | Unset = UNSET
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.heat_cell_dto import HeatCellDto # noqa: PLC0415
        from ..models.team_activity_row_dto import TeamActivityRowDto # noqa: PLC0415
        from ..models.team_activity_summary_dto import TeamActivitySummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows

        heatmap: list[dict[str, Any]] | None | Unset
        if isinstance(self.heatmap, Unset):
            heatmap = UNSET
        elif isinstance(self.heatmap, list):
            heatmap = []
            for heatmap_type_0_item_data in self.heatmap:
                heatmap_type_0_item = heatmap_type_0_item_data.to_dict()
                heatmap.append(heatmap_type_0_item)


        else:
            heatmap = self.heatmap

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
        if rows is not UNSET:
            field_dict["rows"] = rows
        if heatmap is not UNSET:
            field_dict["heatmap"] = heatmap
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.heat_cell_dto import HeatCellDto # noqa: PLC0415
        from ..models.team_activity_row_dto import TeamActivityRowDto # noqa: PLC0415
        from ..models.team_activity_summary_dto import TeamActivitySummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: TeamActivitySummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = TeamActivitySummaryDto.from_dict(_summary)




        def _parse_rows(data: object) -> list[TeamActivityRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = TeamActivityRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TeamActivityRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        def _parse_heatmap(data: object) -> list[HeatCellDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                heatmap_type_0 = []
                _heatmap_type_0 = data
                for heatmap_type_0_item_data in (_heatmap_type_0):
                    heatmap_type_0_item = HeatCellDto.from_dict(heatmap_type_0_item_data)



                    heatmap_type_0.append(heatmap_type_0_item)

                return heatmap_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HeatCellDto] | None | Unset, data)

        heatmap = _parse_heatmap(d.pop("heatmap", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        team_activity_dto = cls(
            summary=summary,
            rows=rows,
            heatmap=heatmap,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return team_activity_dto

