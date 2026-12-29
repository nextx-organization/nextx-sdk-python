from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RevenuePointDto")



@_attrs_define
class RevenuePointDto:
    

    period: datetime.date | Unset = UNSET
    """ Kỳ """
    series: None | str | Unset = UNSET
    """ Ký hiệu """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    docs: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.isoformat()

        series: None | str | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        else:
            series = self.series

        amount = self.amount

        docs = self.docs


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if period is not UNSET:
            field_dict["period"] = period
        if series is not UNSET:
            field_dict["series"] = series
        if amount is not UNSET:
            field_dict["amount"] = amount
        if docs is not UNSET:
            field_dict["docs"] = docs

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _period = d.pop("period", UNSET)
        period: datetime.date | Unset
        if isinstance(_period,  Unset):
            period = UNSET
        else:
            period = datetime.date.fromisoformat(_period)




        def _parse_series(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        series = _parse_series(d.pop("series", UNSET))


        amount = d.pop("amount", UNSET)

        docs = d.pop("docs", UNSET)

        revenue_point_dto = cls(
            period=period,
            series=series,
            amount=amount,
            docs=docs,
        )

        return revenue_point_dto

