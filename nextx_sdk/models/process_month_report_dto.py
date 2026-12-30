from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.gate_override_report_dto import GateOverrideReportDto
  from ..models.incident_report_dto import IncidentReportDto





T = TypeVar("T", bound="ProcessMonthReportDto")



@_attrs_define
class ProcessMonthReportDto:
    

    gates: GateOverrideReportDto | Unset = UNSET
    incidents: IncidentReportDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_override_report_dto import GateOverrideReportDto # noqa: PLC0415
        from ..models.incident_report_dto import IncidentReportDto # noqa: PLC0415
        gates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gates, Unset):
            gates = self.gates.to_dict()

        incidents: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incidents, Unset):
            incidents = self.incidents.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if gates is not UNSET:
            field_dict["gates"] = gates
        if incidents is not UNSET:
            field_dict["incidents"] = incidents

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_override_report_dto import GateOverrideReportDto # noqa: PLC0415
        from ..models.incident_report_dto import IncidentReportDto # noqa: PLC0415
        d = dict(src_dict)
        _gates = d.pop("gates", UNSET)
        gates: GateOverrideReportDto | Unset
        if isinstance(_gates,  Unset):
            gates = UNSET
        else:
            gates = GateOverrideReportDto.from_dict(_gates)




        _incidents = d.pop("incidents", UNSET)
        incidents: IncidentReportDto | Unset
        if isinstance(_incidents,  Unset):
            incidents = UNSET
        else:
            incidents = IncidentReportDto.from_dict(_incidents)




        process_month_report_dto = cls(
            gates=gates,
            incidents=incidents,
        )

        return process_month_report_dto

