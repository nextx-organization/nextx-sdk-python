from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.budget_month_amount_dto import BudgetMonthAmountDto
  from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto
  from ..models.budget_vs_actual_row_dto import BudgetVsActualRowDto





T = TypeVar("T", bound="BudgetVsActualSectionDto")



@_attrs_define
class BudgetVsActualSectionDto:
    

    kind: None | str | Unset = UNSET
    """ Loại """
    rows: list[BudgetVsActualRowDto] | None | Unset = UNSET
    """ Các dòng """
    total: BudgetVsActualFiguresDto | Unset = UNSET
    months: list[BudgetMonthAmountDto] | None | Unset = UNSET
    """ Các tháng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        from ..models.budget_vs_actual_row_dto import BudgetVsActualRowDto # noqa: PLC0415
        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kind is not UNSET:
            field_dict["kind"] = kind
        if rows is not UNSET:
            field_dict["rows"] = rows
        if total is not UNSET:
            field_dict["total"] = total
        if months is not UNSET:
            field_dict["months"] = months

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        from ..models.budget_vs_actual_row_dto import BudgetVsActualRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        def _parse_rows(data: object) -> list[BudgetVsActualRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = BudgetVsActualRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetVsActualRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        _total = d.pop("total", UNSET)
        total: BudgetVsActualFiguresDto | Unset
        if isinstance(_total,  Unset):
            total = UNSET
        else:
            total = BudgetVsActualFiguresDto.from_dict(_total)




        def _parse_months(data: object) -> list[BudgetMonthAmountDto] | None | Unset:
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
                    months_type_0_item = BudgetMonthAmountDto.from_dict(months_type_0_item_data)



                    months_type_0.append(months_type_0_item)

                return months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetMonthAmountDto] | None | Unset, data)

        months = _parse_months(d.pop("months", UNSET))


        budget_vs_actual_section_dto = cls(
            kind=kind,
            rows=rows,
            total=total,
            months=months,
        )

        return budget_vs_actual_section_dto

