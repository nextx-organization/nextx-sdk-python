from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.cash_flow_month_dto import CashFlowMonthDto





T = TypeVar("T", bound="CashFlowForecastDto")



@_attrs_define
class CashFlowForecastDto:
    

    legal_entity_id: UUID | Unset = UNSET
    """ Id pháp nhân """
    from_: datetime.date | Unset = UNSET
    """ Từ ngày """
    plan_id: None | Unset | UUID = UNSET
    """ Id kế hoạch """
    opening_cash: float | Unset = UNSET
    """ Tiền đầu kỳ, VND """
    overdue_receivables: float | Unset = UNSET
    """ Nợ phải thu quá hạn, VND """
    overdue_payables: float | Unset = UNSET
    """ Nợ phải trả quá hạn, VND """
    crm_overdue: float | Unset = UNSET
    """ Tiền hợp đồng CRM quá hạn, VND """
    months: list[CashFlowMonthDto] | None | Unset = UNSET
    """ Các tháng """
    lowest_closing: float | Unset = UNSET
    """ Số dư thấp nhất, VND """
    lowest_month: datetime.date | Unset = UNSET
    """ Tháng có số dư thấp nhất """
    warnings: list[str] | None | Unset = UNSET
    """ Các cảnh báo """





    def to_dict(self) -> dict[str, Any]:
        from ..models.cash_flow_month_dto import CashFlowMonthDto # noqa: PLC0415
        legal_entity_id: str | Unset = UNSET
        if not isinstance(self.legal_entity_id, Unset):
            legal_entity_id = str(self.legal_entity_id)

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        plan_id: None | str | Unset
        if isinstance(self.plan_id, Unset):
            plan_id = UNSET
        elif isinstance(self.plan_id, UUID):
            plan_id = str(self.plan_id)
        else:
            plan_id = self.plan_id

        opening_cash = self.opening_cash

        overdue_receivables = self.overdue_receivables

        overdue_payables = self.overdue_payables

        crm_overdue = self.crm_overdue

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

        lowest_closing = self.lowest_closing

        lowest_month: str | Unset = UNSET
        if not isinstance(self.lowest_month, Unset):
            lowest_month = self.lowest_month.isoformat()

        warnings: list[str] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = self.warnings


        else:
            warnings = self.warnings


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if legal_entity_id is not UNSET:
            field_dict["legalEntityId"] = legal_entity_id
        if from_ is not UNSET:
            field_dict["from"] = from_
        if plan_id is not UNSET:
            field_dict["planId"] = plan_id
        if opening_cash is not UNSET:
            field_dict["openingCash"] = opening_cash
        if overdue_receivables is not UNSET:
            field_dict["overdueReceivables"] = overdue_receivables
        if overdue_payables is not UNSET:
            field_dict["overduePayables"] = overdue_payables
        if crm_overdue is not UNSET:
            field_dict["crmOverdue"] = crm_overdue
        if months is not UNSET:
            field_dict["months"] = months
        if lowest_closing is not UNSET:
            field_dict["lowestClosing"] = lowest_closing
        if lowest_month is not UNSET:
            field_dict["lowestMonth"] = lowest_month
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cash_flow_month_dto import CashFlowMonthDto # noqa: PLC0415
        d = dict(src_dict)
        _legal_entity_id = d.pop("legalEntityId", UNSET)
        legal_entity_id: UUID | Unset
        if isinstance(_legal_entity_id,  Unset):
            legal_entity_id = UNSET
        else:
            legal_entity_id = UUID(_legal_entity_id)




        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)




        def _parse_plan_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_id_type_0 = UUID(data)



                return plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        plan_id = _parse_plan_id(d.pop("planId", UNSET))


        opening_cash = d.pop("openingCash", UNSET)

        overdue_receivables = d.pop("overdueReceivables", UNSET)

        overdue_payables = d.pop("overduePayables", UNSET)

        crm_overdue = d.pop("crmOverdue", UNSET)

        def _parse_months(data: object) -> list[CashFlowMonthDto] | None | Unset:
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
                    months_type_0_item = CashFlowMonthDto.from_dict(months_type_0_item_data)



                    months_type_0.append(months_type_0_item)

                return months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CashFlowMonthDto] | None | Unset, data)

        months = _parse_months(d.pop("months", UNSET))


        lowest_closing = d.pop("lowestClosing", UNSET)

        _lowest_month = d.pop("lowestMonth", UNSET)
        lowest_month: datetime.date | Unset
        if isinstance(_lowest_month,  Unset):
            lowest_month = UNSET
        else:
            lowest_month = datetime.date.fromisoformat(_lowest_month)




        def _parse_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))


        cash_flow_forecast_dto = cls(
            legal_entity_id=legal_entity_id,
            from_=from_,
            plan_id=plan_id,
            opening_cash=opening_cash,
            overdue_receivables=overdue_receivables,
            overdue_payables=overdue_payables,
            crm_overdue=crm_overdue,
            months=months,
            lowest_closing=lowest_closing,
            lowest_month=lowest_month,
            warnings=warnings,
        )

        return cash_flow_forecast_dto

