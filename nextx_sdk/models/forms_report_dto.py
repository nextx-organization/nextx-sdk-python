from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.form_report_item_dto import FormReportItemDto
  from ..models.forms_by_source_dto import FormsBySourceDto
  from ..models.forms_report_kpi_dto import FormsReportKpiDto
  from ..models.forms_submits_by_day_dto import FormsSubmitsByDayDto





T = TypeVar("T", bound="FormsReportDto")



@_attrs_define
class FormsReportDto:
    

    kpis: FormsReportKpiDto | Unset = UNSET
    forms: list[FormReportItemDto] | None | Unset = UNSET
    """ Các biểu mẫu """
    by_day: list[FormsSubmitsByDayDto] | None | Unset = UNSET
    """ Số liệu theo ngày """
    by_source: list[FormsBySourceDto] | None | Unset = UNSET
    """ Số liệu theo nguồn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.form_report_item_dto import FormReportItemDto # noqa: PLC0415
        from ..models.forms_by_source_dto import FormsBySourceDto # noqa: PLC0415
        from ..models.forms_report_kpi_dto import FormsReportKpiDto # noqa: PLC0415
        from ..models.forms_submits_by_day_dto import FormsSubmitsByDayDto # noqa: PLC0415
        kpis: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpis, Unset):
            kpis = self.kpis.to_dict()

        forms: list[dict[str, Any]] | None | Unset
        if isinstance(self.forms, Unset):
            forms = UNSET
        elif isinstance(self.forms, list):
            forms = []
            for forms_type_0_item_data in self.forms:
                forms_type_0_item = forms_type_0_item_data.to_dict()
                forms.append(forms_type_0_item)


        else:
            forms = self.forms

        by_day: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_day, Unset):
            by_day = UNSET
        elif isinstance(self.by_day, list):
            by_day = []
            for by_day_type_0_item_data in self.by_day:
                by_day_type_0_item = by_day_type_0_item_data.to_dict()
                by_day.append(by_day_type_0_item)


        else:
            by_day = self.by_day

        by_source: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_source, Unset):
            by_source = UNSET
        elif isinstance(self.by_source, list):
            by_source = []
            for by_source_type_0_item_data in self.by_source:
                by_source_type_0_item = by_source_type_0_item_data.to_dict()
                by_source.append(by_source_type_0_item)


        else:
            by_source = self.by_source


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kpis is not UNSET:
            field_dict["kpis"] = kpis
        if forms is not UNSET:
            field_dict["forms"] = forms
        if by_day is not UNSET:
            field_dict["byDay"] = by_day
        if by_source is not UNSET:
            field_dict["bySource"] = by_source

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_report_item_dto import FormReportItemDto # noqa: PLC0415
        from ..models.forms_by_source_dto import FormsBySourceDto # noqa: PLC0415
        from ..models.forms_report_kpi_dto import FormsReportKpiDto # noqa: PLC0415
        from ..models.forms_submits_by_day_dto import FormsSubmitsByDayDto # noqa: PLC0415
        d = dict(src_dict)
        _kpis = d.pop("kpis", UNSET)
        kpis: FormsReportKpiDto | Unset
        if isinstance(_kpis,  Unset):
            kpis = UNSET
        else:
            kpis = FormsReportKpiDto.from_dict(_kpis)




        def _parse_forms(data: object) -> list[FormReportItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                forms_type_0 = []
                _forms_type_0 = data
                for forms_type_0_item_data in (_forms_type_0):
                    forms_type_0_item = FormReportItemDto.from_dict(forms_type_0_item_data)



                    forms_type_0.append(forms_type_0_item)

                return forms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FormReportItemDto] | None | Unset, data)

        forms = _parse_forms(d.pop("forms", UNSET))


        def _parse_by_day(data: object) -> list[FormsSubmitsByDayDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_day_type_0 = []
                _by_day_type_0 = data
                for by_day_type_0_item_data in (_by_day_type_0):
                    by_day_type_0_item = FormsSubmitsByDayDto.from_dict(by_day_type_0_item_data)



                    by_day_type_0.append(by_day_type_0_item)

                return by_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FormsSubmitsByDayDto] | None | Unset, data)

        by_day = _parse_by_day(d.pop("byDay", UNSET))


        def _parse_by_source(data: object) -> list[FormsBySourceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_source_type_0 = []
                _by_source_type_0 = data
                for by_source_type_0_item_data in (_by_source_type_0):
                    by_source_type_0_item = FormsBySourceDto.from_dict(by_source_type_0_item_data)



                    by_source_type_0.append(by_source_type_0_item)

                return by_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FormsBySourceDto] | None | Unset, data)

        by_source = _parse_by_source(d.pop("bySource", UNSET))


        forms_report_dto = cls(
            kpis=kpis,
            forms=forms,
            by_day=by_day,
            by_source=by_source,
        )

        return forms_report_dto

