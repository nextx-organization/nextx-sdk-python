from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.support_day_dto import SupportDayDto
  from ..models.support_group_row_dto import SupportGroupRowDto
  from ..models.support_summary_dto import SupportSummaryDto





T = TypeVar("T", bound="SupportReportDto")



@_attrs_define
class SupportReportDto:
    

    summary: SupportSummaryDto | Unset = UNSET
    days: list[SupportDayDto] | None | Unset = UNSET
    """ Số ngày """
    by: None | str | Unset = UNSET
    """ Chiều phân nhóm, tuỳ báo cáo: staff, branch, source hoặc lifecycle """
    rows: list[SupportGroupRowDto] | None | Unset = UNSET
    """ Các dòng """
    by_category: list[SupportGroupRowDto] | None | Unset = UNSET
    """ Chia theo danh mục phiếu """
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.support_day_dto import SupportDayDto # noqa: PLC0415
        from ..models.support_group_row_dto import SupportGroupRowDto # noqa: PLC0415
        from ..models.support_summary_dto import SupportSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        days: list[dict[str, Any]] | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        elif isinstance(self.days, list):
            days = []
            for days_type_0_item_data in self.days:
                days_type_0_item = days_type_0_item_data.to_dict()
                days.append(days_type_0_item)


        else:
            days = self.days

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

        by_category: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_category, Unset):
            by_category = UNSET
        elif isinstance(self.by_category, list):
            by_category = []
            for by_category_type_0_item_data in self.by_category:
                by_category_type_0_item = by_category_type_0_item_data.to_dict()
                by_category.append(by_category_type_0_item)


        else:
            by_category = self.by_category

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
        if days is not UNSET:
            field_dict["days"] = days
        if by is not UNSET:
            field_dict["by"] = by
        if rows is not UNSET:
            field_dict["rows"] = rows
        if by_category is not UNSET:
            field_dict["byCategory"] = by_category
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.support_day_dto import SupportDayDto # noqa: PLC0415
        from ..models.support_group_row_dto import SupportGroupRowDto # noqa: PLC0415
        from ..models.support_summary_dto import SupportSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: SupportSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = SupportSummaryDto.from_dict(_summary)




        def _parse_days(data: object) -> list[SupportDayDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = []
                _days_type_0 = data
                for days_type_0_item_data in (_days_type_0):
                    days_type_0_item = SupportDayDto.from_dict(days_type_0_item_data)



                    days_type_0.append(days_type_0_item)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SupportDayDto] | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))


        def _parse_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        by = _parse_by(d.pop("by", UNSET))


        def _parse_rows(data: object) -> list[SupportGroupRowDto] | None | Unset:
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
                    rows_type_0_item = SupportGroupRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SupportGroupRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        def _parse_by_category(data: object) -> list[SupportGroupRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_category_type_0 = []
                _by_category_type_0 = data
                for by_category_type_0_item_data in (_by_category_type_0):
                    by_category_type_0_item = SupportGroupRowDto.from_dict(by_category_type_0_item_data)



                    by_category_type_0.append(by_category_type_0_item)

                return by_category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SupportGroupRowDto] | None | Unset, data)

        by_category = _parse_by_category(d.pop("byCategory", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        support_report_dto = cls(
            summary=summary,
            days=days,
            by=by,
            rows=rows,
            by_category=by_category,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return support_report_dto

