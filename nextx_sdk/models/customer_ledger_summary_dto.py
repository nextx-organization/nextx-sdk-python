from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CustomerLedgerSummaryDto")



@_attrs_define
class CustomerLedgerSummaryDto:
    

    total_debit: float | Unset = UNSET
    """ Tổng bên nợ, VND """
    total_credit: float | Unset = UNSET
    """ Tổng bên có, VND """





    def to_dict(self) -> dict[str, Any]:
        total_debit = self.total_debit

        total_credit = self.total_credit


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_debit is not UNSET:
            field_dict["totalDebit"] = total_debit
        if total_credit is not UNSET:
            field_dict["totalCredit"] = total_credit

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_debit = d.pop("totalDebit", UNSET)

        total_credit = d.pop("totalCredit", UNSET)

        customer_ledger_summary_dto = cls(
            total_debit=total_debit,
            total_credit=total_credit,
        )

        return customer_ledger_summary_dto

