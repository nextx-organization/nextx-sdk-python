from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="QuotationAnnualSummary")



@_attrs_define
class QuotationAnnualSummary:
    

    first_year_total: float | Unset = UNSET
    """ Tổng năm đầu, VND """
    recurring_annual_total: float | Unset = UNSET
    """ Phí hằng năm, VND """





    def to_dict(self) -> dict[str, Any]:
        first_year_total = self.first_year_total

        recurring_annual_total = self.recurring_annual_total


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if first_year_total is not UNSET:
            field_dict["firstYearTotal"] = first_year_total
        if recurring_annual_total is not UNSET:
            field_dict["recurringAnnualTotal"] = recurring_annual_total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_year_total = d.pop("firstYearTotal", UNSET)

        recurring_annual_total = d.pop("recurringAnnualTotal", UNSET)

        quotation_annual_summary = cls(
            first_year_total=first_year_total,
            recurring_annual_total=recurring_annual_total,
        )

        return quotation_annual_summary

