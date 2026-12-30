from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.care_staff_row_dto import CareStaffRowDto
  from ..models.care_summary_dto import CareSummaryDto
  from ..models.care_week_dto import CareWeekDto





T = TypeVar("T", bound="CareReportDto")



@_attrs_define
class CareReportDto:
    

    summary: CareSummaryDto | Unset = UNSET
    weeks: list[CareWeekDto] | None | Unset = UNSET
    by_staff: list[CareStaffRowDto] | None | Unset = UNSET
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.care_staff_row_dto import CareStaffRowDto # noqa: PLC0415
        from ..models.care_summary_dto import CareSummaryDto # noqa: PLC0415
        from ..models.care_week_dto import CareWeekDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        weeks: list[dict[str, Any]] | None | Unset
        if isinstance(self.weeks, Unset):
            weeks = UNSET
        elif isinstance(self.weeks, list):
            weeks = []
            for weeks_type_0_item_data in self.weeks:
                weeks_type_0_item = weeks_type_0_item_data.to_dict()
                weeks.append(weeks_type_0_item)


        else:
            weeks = self.weeks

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
        if weeks is not UNSET:
            field_dict["weeks"] = weeks
        if by_staff is not UNSET:
            field_dict["byStaff"] = by_staff
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.care_staff_row_dto import CareStaffRowDto # noqa: PLC0415
        from ..models.care_summary_dto import CareSummaryDto # noqa: PLC0415
        from ..models.care_week_dto import CareWeekDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: CareSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = CareSummaryDto.from_dict(_summary)




        def _parse_weeks(data: object) -> list[CareWeekDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weeks_type_0 = []
                _weeks_type_0 = data
                for weeks_type_0_item_data in (_weeks_type_0):
                    weeks_type_0_item = CareWeekDto.from_dict(weeks_type_0_item_data)



                    weeks_type_0.append(weeks_type_0_item)

                return weeks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CareWeekDto] | None | Unset, data)

        weeks = _parse_weeks(d.pop("weeks", UNSET))


        def _parse_by_staff(data: object) -> list[CareStaffRowDto] | None | Unset:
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
                    by_staff_type_0_item = CareStaffRowDto.from_dict(by_staff_type_0_item_data)



                    by_staff_type_0.append(by_staff_type_0_item)

                return by_staff_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CareStaffRowDto] | None | Unset, data)

        by_staff = _parse_by_staff(d.pop("byStaff", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        care_report_dto = cls(
            summary=summary,
            weeks=weeks,
            by_staff=by_staff,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return care_report_dto

