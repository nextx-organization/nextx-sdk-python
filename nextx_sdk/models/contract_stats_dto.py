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
  from ..models.contract_stats_dto_status_counts_type_0 import ContractStatsDtoStatusCountsType0





T = TypeVar("T", bound="ContractStatsDto")



@_attrs_define
class ContractStatsDto:
    

    total_contracts: int
    """ Tổng số hợp đồng """
    active_contracts: int
    """ Số hợp đồng đang hiệu lực """
    expired_contracts: int
    """ Số hợp đồng đã hết hạn """
    frozen_contracts: int
    """ Số hợp đồng đang bảo lưu """
    period_from: datetime.date
    """ Kỳ từ ngày """
    period_to: datetime.date
    """ Kỳ đến ngày """
    expiring_warning_days: int
    """ Còn bao nhiêu ngày thì tính là sắp hết hạn """
    revenue_this_month: int | None | Unset = UNSET
    """ Doanh thu trong kỳ, VND; `null` khi khoá thiếu quyền xem tổng tiền """
    status_counts: ContractStatsDtoStatusCountsType0 | None | Unset = UNSET
    """ Số lượng theo từng trạng thái """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_stats_dto_status_counts_type_0 import ContractStatsDtoStatusCountsType0 # noqa: PLC0415
        total_contracts = self.total_contracts

        active_contracts = self.active_contracts

        expired_contracts = self.expired_contracts

        frozen_contracts = self.frozen_contracts

        period_from = self.period_from.isoformat()

        period_to = self.period_to.isoformat()

        expiring_warning_days = self.expiring_warning_days

        revenue_this_month: int | None | Unset
        if isinstance(self.revenue_this_month, Unset):
            revenue_this_month = UNSET
        else:
            revenue_this_month = self.revenue_this_month

        status_counts: dict[str, Any] | None | Unset
        if isinstance(self.status_counts, Unset):
            status_counts = UNSET
        elif isinstance(self.status_counts, ContractStatsDtoStatusCountsType0):
            status_counts = self.status_counts.to_dict()
        else:
            status_counts = self.status_counts


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalContracts": total_contracts,
            "activeContracts": active_contracts,
            "expiredContracts": expired_contracts,
            "frozenContracts": frozen_contracts,
            "periodFrom": period_from,
            "periodTo": period_to,
            "expiringWarningDays": expiring_warning_days,
        })
        if revenue_this_month is not UNSET:
            field_dict["revenueThisMonth"] = revenue_this_month
        if status_counts is not UNSET:
            field_dict["statusCounts"] = status_counts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_stats_dto_status_counts_type_0 import ContractStatsDtoStatusCountsType0 # noqa: PLC0415
        d = dict(src_dict)
        total_contracts = d.pop("totalContracts")

        active_contracts = d.pop("activeContracts")

        expired_contracts = d.pop("expiredContracts")

        frozen_contracts = d.pop("frozenContracts")

        period_from = datetime.date.fromisoformat(d.pop("periodFrom"))




        period_to = datetime.date.fromisoformat(d.pop("periodTo"))




        expiring_warning_days = d.pop("expiringWarningDays")

        def _parse_revenue_this_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        revenue_this_month = _parse_revenue_this_month(d.pop("revenueThisMonth", UNSET))


        def _parse_status_counts(data: object) -> ContractStatsDtoStatusCountsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                status_counts_type_0 = ContractStatsDtoStatusCountsType0.from_dict(data)



                return status_counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractStatsDtoStatusCountsType0 | None | Unset, data)

        status_counts = _parse_status_counts(d.pop("statusCounts", UNSET))


        contract_stats_dto = cls(
            total_contracts=total_contracts,
            active_contracts=active_contracts,
            expired_contracts=expired_contracts,
            frozen_contracts=frozen_contracts,
            period_from=period_from,
            period_to=period_to,
            expiring_warning_days=expiring_warning_days,
            revenue_this_month=revenue_this_month,
            status_counts=status_counts,
        )

        return contract_stats_dto

