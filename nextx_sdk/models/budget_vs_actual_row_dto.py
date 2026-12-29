from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.budget_month_amount_dto import BudgetMonthAmountDto
  from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto





T = TypeVar("T", bound="BudgetVsActualRowDto")



@_attrs_define
class BudgetVsActualRowDto:
    

    budget_item_id: UUID | Unset = UNSET
    """ Id khoản mục ngân sách """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    parent_id: None | Unset | UUID = UNSET
    """ Id mục cha """
    kind: None | str | Unset = UNSET
    """ Loại """
    level: int | Unset = UNSET
    """ Cấp """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    is_leaf: bool | Unset = UNSET
    """ Không có mục con """
    figures: BudgetVsActualFiguresDto | Unset = UNSET
    months: list[BudgetMonthAmountDto] | None | Unset = UNSET
    """ Các tháng """
    children: list[BudgetVsActualRowDto] | None | Unset = UNSET
    """ Các mục con """





    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        budget_item_id: str | Unset = UNSET
        if not isinstance(self.budget_item_id, Unset):
            budget_item_id = str(self.budget_item_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        parent_id: None | str | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        elif isinstance(self.parent_id, UUID):
            parent_id = str(self.parent_id)
        else:
            parent_id = self.parent_id

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        level = self.level

        sort_order = self.sort_order

        is_active = self.is_active

        is_leaf = self.is_leaf

        figures: dict[str, Any] | Unset = UNSET
        if not isinstance(self.figures, Unset):
            figures = self.figures.to_dict()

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

        children: list[dict[str, Any]] | None | Unset
        if isinstance(self.children, Unset):
            children = UNSET
        elif isinstance(self.children, list):
            children = []
            for children_type_0_item_data in self.children:
                children_type_0_item = children_type_0_item_data.to_dict()
                children.append(children_type_0_item)


        else:
            children = self.children


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if budget_item_id is not UNSET:
            field_dict["budgetItemId"] = budget_item_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if level is not UNSET:
            field_dict["level"] = level
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if is_leaf is not UNSET:
            field_dict["isLeaf"] = is_leaf
        if figures is not UNSET:
            field_dict["figures"] = figures
        if months is not UNSET:
            field_dict["months"] = months
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_month_amount_dto import BudgetMonthAmountDto # noqa: PLC0415
        from ..models.budget_vs_actual_figures_dto import BudgetVsActualFiguresDto # noqa: PLC0415
        d = dict(src_dict)
        _budget_item_id = d.pop("budgetItemId", UNSET)
        budget_item_id: UUID | Unset
        if isinstance(_budget_item_id,  Unset):
            budget_item_id = UNSET
        else:
            budget_item_id = UUID(_budget_item_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_parent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_id_type_0 = UUID(data)



                return parent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_id = _parse_parent_id(d.pop("parentId", UNSET))


        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        level = d.pop("level", UNSET)

        sort_order = d.pop("sortOrder", UNSET)

        is_active = d.pop("isActive", UNSET)

        is_leaf = d.pop("isLeaf", UNSET)

        _figures = d.pop("figures", UNSET)
        figures: BudgetVsActualFiguresDto | Unset
        if isinstance(_figures,  Unset):
            figures = UNSET
        else:
            figures = BudgetVsActualFiguresDto.from_dict(_figures)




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


        def _parse_children(data: object) -> list[BudgetVsActualRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                children_type_0 = []
                _children_type_0 = data
                for children_type_0_item_data in (_children_type_0):
                    children_type_0_item = BudgetVsActualRowDto.from_dict(children_type_0_item_data)



                    children_type_0.append(children_type_0_item)

                return children_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetVsActualRowDto] | None | Unset, data)

        children = _parse_children(d.pop("children", UNSET))


        budget_vs_actual_row_dto = cls(
            budget_item_id=budget_item_id,
            code=code,
            name=name,
            parent_id=parent_id,
            kind=kind,
            level=level,
            sort_order=sort_order,
            is_active=is_active,
            is_leaf=is_leaf,
            figures=figures,
            months=months,
            children=children,
        )

        return budget_vs_actual_row_dto

