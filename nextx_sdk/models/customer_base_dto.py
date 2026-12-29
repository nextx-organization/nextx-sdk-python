from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.customer_base_row_dto import CustomerBaseRowDto
  from ..models.customer_base_summary_dto import CustomerBaseSummaryDto
  from ..models.customer_growth_point_dto import CustomerGrowthPointDto





T = TypeVar("T", bound="CustomerBaseDto")



@_attrs_define
class CustomerBaseDto:
    

    as_of: datetime.date | Unset = UNSET
    """ Số liệu tính đến thời điểm """
    summary: CustomerBaseSummaryDto | Unset = UNSET
    growth: list[CustomerGrowthPointDto] | None | Unset = UNSET
    by: None | str | Unset = UNSET
    """ Chiều phân nhóm, tuỳ báo cáo: staff, branch, source hoặc lifecycle """
    rows: list[CustomerBaseRowDto] | None | Unset = UNSET
    """ Các dòng """
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.customer_base_row_dto import CustomerBaseRowDto # noqa: PLC0415
        from ..models.customer_base_summary_dto import CustomerBaseSummaryDto # noqa: PLC0415
        from ..models.customer_growth_point_dto import CustomerGrowthPointDto # noqa: PLC0415
        as_of: str | Unset = UNSET
        if not isinstance(self.as_of, Unset):
            as_of = self.as_of.isoformat()

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        growth: list[dict[str, Any]] | None | Unset
        if isinstance(self.growth, Unset):
            growth = UNSET
        elif isinstance(self.growth, list):
            growth = []
            for growth_type_0_item_data in self.growth:
                growth_type_0_item = growth_type_0_item_data.to_dict()
                growth.append(growth_type_0_item)


        else:
            growth = self.growth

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

        scope_restricted = self.scope_restricted

        metric_version: None | str | Unset
        if isinstance(self.metric_version, Unset):
            metric_version = UNSET
        else:
            metric_version = self.metric_version


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if summary is not UNSET:
            field_dict["summary"] = summary
        if growth is not UNSET:
            field_dict["growth"] = growth
        if by is not UNSET:
            field_dict["by"] = by
        if rows is not UNSET:
            field_dict["rows"] = rows
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_base_row_dto import CustomerBaseRowDto # noqa: PLC0415
        from ..models.customer_base_summary_dto import CustomerBaseSummaryDto # noqa: PLC0415
        from ..models.customer_growth_point_dto import CustomerGrowthPointDto # noqa: PLC0415
        d = dict(src_dict)
        _as_of = d.pop("asOf", UNSET)
        as_of: datetime.date | Unset
        if isinstance(_as_of,  Unset):
            as_of = UNSET
        else:
            as_of = datetime.date.fromisoformat(_as_of)




        _summary = d.pop("summary", UNSET)
        summary: CustomerBaseSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = CustomerBaseSummaryDto.from_dict(_summary)




        def _parse_growth(data: object) -> list[CustomerGrowthPointDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                growth_type_0 = []
                _growth_type_0 = data
                for growth_type_0_item_data in (_growth_type_0):
                    growth_type_0_item = CustomerGrowthPointDto.from_dict(growth_type_0_item_data)



                    growth_type_0.append(growth_type_0_item)

                return growth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CustomerGrowthPointDto] | None | Unset, data)

        growth = _parse_growth(d.pop("growth", UNSET))


        def _parse_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        by = _parse_by(d.pop("by", UNSET))


        def _parse_rows(data: object) -> list[CustomerBaseRowDto] | None | Unset:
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
                    rows_type_0_item = CustomerBaseRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CustomerBaseRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        customer_base_dto = cls(
            as_of=as_of,
            summary=summary,
            growth=growth,
            by=by,
            rows=rows,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return customer_base_dto

