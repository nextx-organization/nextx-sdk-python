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
  from ..models.lead_speed_bucket_dto import LeadSpeedBucketDto
  from ..models.lead_speed_row_dto import LeadSpeedRowDto
  from ..models.lead_speed_summary_dto import LeadSpeedSummaryDto





T = TypeVar("T", bound="LeadSpeedDto")



@_attrs_define
class LeadSpeedDto:
    

    summary: LeadSpeedSummaryDto | Unset = UNSET
    by: None | str | Unset = UNSET
    """ Chiều phân nhóm, tuỳ báo cáo: staff, branch, source hoặc lifecycle """
    rows: list[LeadSpeedRowDto] | None | Unset = UNSET
    """ Các dòng """
    buckets: list[LeadSpeedBucketDto] | None | Unset = UNSET
    arrivals: list[HeatCellDto] | None | Unset = UNSET
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.heat_cell_dto import HeatCellDto # noqa: PLC0415
        from ..models.lead_speed_bucket_dto import LeadSpeedBucketDto # noqa: PLC0415
        from ..models.lead_speed_row_dto import LeadSpeedRowDto # noqa: PLC0415
        from ..models.lead_speed_summary_dto import LeadSpeedSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        by: None | str | Unset
        if isinstance(self.by, Unset):
            by = UNSET
        else:
            by = self.by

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

        buckets: list[dict[str, Any]] | None | Unset
        if isinstance(self.buckets, Unset):
            buckets = UNSET
        elif isinstance(self.buckets, list):
            buckets = []
            for buckets_type_0_item_data in self.buckets:
                buckets_type_0_item = buckets_type_0_item_data.to_dict()
                buckets.append(buckets_type_0_item)


        else:
            buckets = self.buckets

        arrivals: list[dict[str, Any]] | None | Unset
        if isinstance(self.arrivals, Unset):
            arrivals = UNSET
        elif isinstance(self.arrivals, list):
            arrivals = []
            for arrivals_type_0_item_data in self.arrivals:
                arrivals_type_0_item = arrivals_type_0_item_data.to_dict()
                arrivals.append(arrivals_type_0_item)


        else:
            arrivals = self.arrivals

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
        if by is not UNSET:
            field_dict["by"] = by
        if rows is not UNSET:
            field_dict["rows"] = rows
        if buckets is not UNSET:
            field_dict["buckets"] = buckets
        if arrivals is not UNSET:
            field_dict["arrivals"] = arrivals
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.heat_cell_dto import HeatCellDto # noqa: PLC0415
        from ..models.lead_speed_bucket_dto import LeadSpeedBucketDto # noqa: PLC0415
        from ..models.lead_speed_row_dto import LeadSpeedRowDto # noqa: PLC0415
        from ..models.lead_speed_summary_dto import LeadSpeedSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: LeadSpeedSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = LeadSpeedSummaryDto.from_dict(_summary)




        def _parse_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        by = _parse_by(d.pop("by", UNSET))


        def _parse_rows(data: object) -> list[LeadSpeedRowDto] | None | Unset:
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
                    rows_type_0_item = LeadSpeedRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadSpeedRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        def _parse_buckets(data: object) -> list[LeadSpeedBucketDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                buckets_type_0 = []
                _buckets_type_0 = data
                for buckets_type_0_item_data in (_buckets_type_0):
                    buckets_type_0_item = LeadSpeedBucketDto.from_dict(buckets_type_0_item_data)



                    buckets_type_0.append(buckets_type_0_item)

                return buckets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadSpeedBucketDto] | None | Unset, data)

        buckets = _parse_buckets(d.pop("buckets", UNSET))


        def _parse_arrivals(data: object) -> list[HeatCellDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                arrivals_type_0 = []
                _arrivals_type_0 = data
                for arrivals_type_0_item_data in (_arrivals_type_0):
                    arrivals_type_0_item = HeatCellDto.from_dict(arrivals_type_0_item_data)



                    arrivals_type_0.append(arrivals_type_0_item)

                return arrivals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HeatCellDto] | None | Unset, data)

        arrivals = _parse_arrivals(d.pop("arrivals", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        lead_speed_dto = cls(
            summary=summary,
            by=by,
            rows=rows,
            buckets=buckets,
            arrivals=arrivals,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return lead_speed_dto

