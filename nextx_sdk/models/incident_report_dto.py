from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.incident_report_dto_by_scenario_type_0 import IncidentReportDtoByScenarioType0





T = TypeVar("T", bound="IncidentReportDto")



@_attrs_define
class IncidentReportDto:
    

    total: int | Unset = UNSET
    """ Tổng số sự cố """
    by_scenario: IncidentReportDtoByScenarioType0 | None | Unset = UNSET
    """ Số lần theo từng loại sự cố """





    def to_dict(self) -> dict[str, Any]:
        from ..models.incident_report_dto_by_scenario_type_0 import IncidentReportDtoByScenarioType0 # noqa: PLC0415
        total = self.total

        by_scenario: dict[str, Any] | None | Unset
        if isinstance(self.by_scenario, Unset):
            by_scenario = UNSET
        elif isinstance(self.by_scenario, IncidentReportDtoByScenarioType0):
            by_scenario = self.by_scenario.to_dict()
        else:
            by_scenario = self.by_scenario


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if by_scenario is not UNSET:
            field_dict["byScenario"] = by_scenario

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.incident_report_dto_by_scenario_type_0 import IncidentReportDtoByScenarioType0 # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        def _parse_by_scenario(data: object) -> IncidentReportDtoByScenarioType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                by_scenario_type_0 = IncidentReportDtoByScenarioType0.from_dict(data)



                return by_scenario_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IncidentReportDtoByScenarioType0 | None | Unset, data)

        by_scenario = _parse_by_scenario(d.pop("byScenario", UNSET))


        incident_report_dto = cls(
            total=total,
            by_scenario=by_scenario,
        )

        return incident_report_dto

