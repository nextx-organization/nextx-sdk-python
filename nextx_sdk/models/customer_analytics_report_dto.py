from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.contract_kind_breakdown_dto import ContractKindBreakdownDto
  from ..models.contract_size_breakdown_dto import ContractSizeBreakdownDto
  from ..models.customer_source_breakdown_dto import CustomerSourceBreakdownDto
  from ..models.monthly_training_rate_dto import MonthlyTrainingRateDto
  from ..models.repeat_customer_ratio_dto import RepeatCustomerRatioDto





T = TypeVar("T", bound="CustomerAnalyticsReportDto")



@_attrs_define
class CustomerAnalyticsReportDto:
    

    sources: CustomerSourceBreakdownDto
    contract_sizes: ContractSizeBreakdownDto
    monthly_training: MonthlyTrainingRateDto
    contract_kinds: ContractKindBreakdownDto
    repeat_customers: RepeatCustomerRatioDto





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_kind_breakdown_dto import ContractKindBreakdownDto # noqa: PLC0415
        from ..models.contract_size_breakdown_dto import ContractSizeBreakdownDto # noqa: PLC0415
        from ..models.customer_source_breakdown_dto import CustomerSourceBreakdownDto # noqa: PLC0415
        from ..models.monthly_training_rate_dto import MonthlyTrainingRateDto # noqa: PLC0415
        from ..models.repeat_customer_ratio_dto import RepeatCustomerRatioDto # noqa: PLC0415
        sources = self.sources.to_dict()

        contract_sizes = self.contract_sizes.to_dict()

        monthly_training = self.monthly_training.to_dict()

        contract_kinds = self.contract_kinds.to_dict()

        repeat_customers = self.repeat_customers.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "sources": sources,
            "contractSizes": contract_sizes,
            "monthlyTraining": monthly_training,
            "contractKinds": contract_kinds,
            "repeatCustomers": repeat_customers,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_kind_breakdown_dto import ContractKindBreakdownDto # noqa: PLC0415
        from ..models.contract_size_breakdown_dto import ContractSizeBreakdownDto # noqa: PLC0415
        from ..models.customer_source_breakdown_dto import CustomerSourceBreakdownDto # noqa: PLC0415
        from ..models.monthly_training_rate_dto import MonthlyTrainingRateDto # noqa: PLC0415
        from ..models.repeat_customer_ratio_dto import RepeatCustomerRatioDto # noqa: PLC0415
        d = dict(src_dict)
        sources = CustomerSourceBreakdownDto.from_dict(d.pop("sources"))




        contract_sizes = ContractSizeBreakdownDto.from_dict(d.pop("contractSizes"))




        monthly_training = MonthlyTrainingRateDto.from_dict(d.pop("monthlyTraining"))




        contract_kinds = ContractKindBreakdownDto.from_dict(d.pop("contractKinds"))




        repeat_customers = RepeatCustomerRatioDto.from_dict(d.pop("repeatCustomers"))




        customer_analytics_report_dto = cls(
            sources=sources,
            contract_sizes=contract_sizes,
            monthly_training=monthly_training,
            contract_kinds=contract_kinds,
            repeat_customers=repeat_customers,
        )

        return customer_analytics_report_dto

