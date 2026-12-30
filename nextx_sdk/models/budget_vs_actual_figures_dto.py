from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BudgetVsActualFiguresDto")



@_attrs_define
class BudgetVsActualFiguresDto:
    

    plan: float | Unset = UNSET
    """ Kế hoạch """
    actual: float | Unset = UNSET
    """ Thực tế, VND """
    variance: float | Unset = UNSET
    """ Chênh lệch, VND """
    percent: float | None | Unset = UNSET
    """ Tỷ lệ, % """





    def to_dict(self) -> dict[str, Any]:
        plan = self.plan

        actual = self.actual

        variance = self.variance

        percent: float | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if plan is not UNSET:
            field_dict["plan"] = plan
        if actual is not UNSET:
            field_dict["actual"] = actual
        if variance is not UNSET:
            field_dict["variance"] = variance
        if percent is not UNSET:
            field_dict["percent"] = percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plan = d.pop("plan", UNSET)

        actual = d.pop("actual", UNSET)

        variance = d.pop("variance", UNSET)

        def _parse_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))


        budget_vs_actual_figures_dto = cls(
            plan=plan,
            actual=actual,
            variance=variance,
            percent=percent,
        )

        return budget_vs_actual_figures_dto

