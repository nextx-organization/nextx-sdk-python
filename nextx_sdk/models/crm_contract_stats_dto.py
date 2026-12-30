from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.contract_stats_previous_month_dto import ContractStatsPreviousMonthDto





T = TypeVar("T", bound="CrmContractStatsDto")



@_attrs_define
class CrmContractStatsDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    total_draft: int | Unset = UNSET
    """ Số nháp """
    total_active: int | Unset = UNSET
    """ Số đang hiệu lực """
    total_cancelled: int | Unset = UNSET
    """ Số đã huỷ """
    total_active_value: float | Unset = UNSET
    """ Tổng giá trị hợp đồng đang hiệu lực, VND """
    expiring_in_30_days: int | Unset = UNSET
    """ Số hợp đồng hết hạn trong 30 ngày tới """
    new_in_period: int | Unset = UNSET
    """ Số mới trong kỳ """
    previous_month: ContractStatsPreviousMonthDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_stats_previous_month_dto import ContractStatsPreviousMonthDto # noqa: PLC0415
        total = self.total

        total_draft = self.total_draft

        total_active = self.total_active

        total_cancelled = self.total_cancelled

        total_active_value = self.total_active_value

        expiring_in_30_days = self.expiring_in_30_days

        new_in_period = self.new_in_period

        previous_month: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous_month, Unset):
            previous_month = self.previous_month.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if total_draft is not UNSET:
            field_dict["totalDraft"] = total_draft
        if total_active is not UNSET:
            field_dict["totalActive"] = total_active
        if total_cancelled is not UNSET:
            field_dict["totalCancelled"] = total_cancelled
        if total_active_value is not UNSET:
            field_dict["totalActiveValue"] = total_active_value
        if expiring_in_30_days is not UNSET:
            field_dict["expiringIn30Days"] = expiring_in_30_days
        if new_in_period is not UNSET:
            field_dict["newInPeriod"] = new_in_period
        if previous_month is not UNSET:
            field_dict["previousMonth"] = previous_month

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_stats_previous_month_dto import ContractStatsPreviousMonthDto # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        total_draft = d.pop("totalDraft", UNSET)

        total_active = d.pop("totalActive", UNSET)

        total_cancelled = d.pop("totalCancelled", UNSET)

        total_active_value = d.pop("totalActiveValue", UNSET)

        expiring_in_30_days = d.pop("expiringIn30Days", UNSET)

        new_in_period = d.pop("newInPeriod", UNSET)

        _previous_month = d.pop("previousMonth", UNSET)
        previous_month: ContractStatsPreviousMonthDto | Unset
        if isinstance(_previous_month,  Unset):
            previous_month = UNSET
        else:
            previous_month = ContractStatsPreviousMonthDto.from_dict(_previous_month)




        crm_contract_stats_dto = cls(
            total=total,
            total_draft=total_draft,
            total_active=total_active,
            total_cancelled=total_cancelled,
            total_active_value=total_active_value,
            expiring_in_30_days=expiring_in_30_days,
            new_in_period=new_in_period,
            previous_month=previous_month,
        )

        return crm_contract_stats_dto

