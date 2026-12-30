from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.contract_activity_metric_dto import ContractActivityMetricDto





T = TypeVar("T", bound="ContractActivityStatsDto")



@_attrs_define
class ContractActivityStatsDto:
    

    from_: datetime.date
    """ Từ ngày """
    to: datetime.date
    """ Đến ngày """
    renewed: ContractActivityMetricDto
    frozen: ContractActivityMetricDto
    upgraded: ContractActivityMetricDto
    downgraded: ContractActivityMetricDto
    transferred: ContractActivityMetricDto
    branch_transferred: ContractActivityMetricDto
    cancelled: ContractActivityMetricDto





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_activity_metric_dto import ContractActivityMetricDto # noqa: PLC0415
        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        renewed = self.renewed.to_dict()

        frozen = self.frozen.to_dict()

        upgraded = self.upgraded.to_dict()

        downgraded = self.downgraded.to_dict()

        transferred = self.transferred.to_dict()

        branch_transferred = self.branch_transferred.to_dict()

        cancelled = self.cancelled.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "from": from_,
            "to": to,
            "renewed": renewed,
            "frozen": frozen,
            "upgraded": upgraded,
            "downgraded": downgraded,
            "transferred": transferred,
            "branchTransferred": branch_transferred,
            "cancelled": cancelled,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_activity_metric_dto import ContractActivityMetricDto # noqa: PLC0415
        d = dict(src_dict)
        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        renewed = ContractActivityMetricDto.from_dict(d.pop("renewed"))




        frozen = ContractActivityMetricDto.from_dict(d.pop("frozen"))




        upgraded = ContractActivityMetricDto.from_dict(d.pop("upgraded"))




        downgraded = ContractActivityMetricDto.from_dict(d.pop("downgraded"))




        transferred = ContractActivityMetricDto.from_dict(d.pop("transferred"))




        branch_transferred = ContractActivityMetricDto.from_dict(d.pop("branchTransferred"))




        cancelled = ContractActivityMetricDto.from_dict(d.pop("cancelled"))




        contract_activity_stats_dto = cls(
            from_=from_,
            to=to,
            renewed=renewed,
            frozen=frozen,
            upgraded=upgraded,
            downgraded=downgraded,
            transferred=transferred,
            branch_transferred=branch_transferred,
            cancelled=cancelled,
        )

        return contract_activity_stats_dto

