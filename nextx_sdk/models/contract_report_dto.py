from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.contract_month_dto import ContractMonthDto
  from ..models.crm_expiring_contract_dto import CrmExpiringContractDto
  from ..models.reports_v2_contract_summary_dto import ReportsV2ContractSummaryDto





T = TypeVar("T", bound="ContractReportDto")



@_attrs_define
class ContractReportDto:
    

    summary: ReportsV2ContractSummaryDto | Unset = UNSET
    months: list[ContractMonthDto] | None | Unset = UNSET
    """ Các tháng """
    expiring: list[CrmExpiringContractDto] | None | Unset = UNSET
    """ Các hợp đồng sắp hết hạn """
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_month_dto import ContractMonthDto # noqa: PLC0415
        from ..models.crm_expiring_contract_dto import CrmExpiringContractDto # noqa: PLC0415
        from ..models.reports_v2_contract_summary_dto import ReportsV2ContractSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        months: list[dict[str, Any]] | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        elif isinstance(self.months, list):
            months = []
            for months_type_0_item_data in self.months:
                months_type_0_item = months_type_0_item_data.to_dict()
                months.append(months_type_0_item)


        else:
            months = self.months

        expiring: list[dict[str, Any]] | None | Unset
        if isinstance(self.expiring, Unset):
            expiring = UNSET
        elif isinstance(self.expiring, list):
            expiring = []
            for expiring_type_0_item_data in self.expiring:
                expiring_type_0_item = expiring_type_0_item_data.to_dict()
                expiring.append(expiring_type_0_item)


        else:
            expiring = self.expiring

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
        if months is not UNSET:
            field_dict["months"] = months
        if expiring is not UNSET:
            field_dict["expiring"] = expiring
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_month_dto import ContractMonthDto # noqa: PLC0415
        from ..models.crm_expiring_contract_dto import CrmExpiringContractDto # noqa: PLC0415
        from ..models.reports_v2_contract_summary_dto import ReportsV2ContractSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: ReportsV2ContractSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = ReportsV2ContractSummaryDto.from_dict(_summary)




        def _parse_months(data: object) -> list[ContractMonthDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                months_type_0 = []
                _months_type_0 = data
                for months_type_0_item_data in (_months_type_0):
                    months_type_0_item = ContractMonthDto.from_dict(months_type_0_item_data)



                    months_type_0.append(months_type_0_item)

                return months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractMonthDto] | None | Unset, data)

        months = _parse_months(d.pop("months", UNSET))


        def _parse_expiring(data: object) -> list[CrmExpiringContractDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expiring_type_0 = []
                _expiring_type_0 = data
                for expiring_type_0_item_data in (_expiring_type_0):
                    expiring_type_0_item = CrmExpiringContractDto.from_dict(expiring_type_0_item_data)



                    expiring_type_0.append(expiring_type_0_item)

                return expiring_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CrmExpiringContractDto] | None | Unset, data)

        expiring = _parse_expiring(d.pop("expiring", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        contract_report_dto = cls(
            summary=summary,
            months=months,
            expiring=expiring,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return contract_report_dto

