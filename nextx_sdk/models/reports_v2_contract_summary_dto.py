from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReportsV2ContractSummaryDto")



@_attrs_define
class ReportsV2ContractSummaryDto:
    

    new: int | Unset = UNSET
    """ Số hợp đồng mới """
    new_value: float | Unset = UNSET
    """ Giá trị hợp đồng mới, VND """
    expiring_in_30: int | Unset = UNSET
    """ Số hợp đồng hết hạn trong 30 ngày tới """
    expired_in_period: int | Unset = UNSET
    """ Số hợp đồng hết hạn trong kỳ """
    renewed: int | Unset = UNSET
    """ Số hợp đồng đã gia hạn """
    renewal_rate: float | Unset = UNSET
    """ Tỷ lệ gia hạn, % """





    def to_dict(self) -> dict[str, Any]:
        new = self.new

        new_value = self.new_value

        expiring_in_30 = self.expiring_in_30

        expired_in_period = self.expired_in_period

        renewed = self.renewed

        renewal_rate = self.renewal_rate


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if new is not UNSET:
            field_dict["new"] = new
        if new_value is not UNSET:
            field_dict["newValue"] = new_value
        if expiring_in_30 is not UNSET:
            field_dict["expiringIn30"] = expiring_in_30
        if expired_in_period is not UNSET:
            field_dict["expiredInPeriod"] = expired_in_period
        if renewed is not UNSET:
            field_dict["renewed"] = renewed
        if renewal_rate is not UNSET:
            field_dict["renewalRate"] = renewal_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new = d.pop("new", UNSET)

        new_value = d.pop("newValue", UNSET)

        expiring_in_30 = d.pop("expiringIn30", UNSET)

        expired_in_period = d.pop("expiredInPeriod", UNSET)

        renewed = d.pop("renewed", UNSET)

        renewal_rate = d.pop("renewalRate", UNSET)

        reports_v2_contract_summary_dto = cls(
            new=new,
            new_value=new_value,
            expiring_in_30=expiring_in_30,
            expired_in_period=expired_in_period,
            renewed=renewed,
            renewal_rate=renewal_rate,
        )

        return reports_v2_contract_summary_dto

